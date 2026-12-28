"""Use the data and validated daily writer on main. Never import code from an artifact."""
import datetime as dt
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time
from urllib.error import HTTPError, URLError

ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / "scripts"))
import daily_digest as daily
import papertrack as pt

STATE, REVIEW, OUTPUT = (ROOT.parent / name for name in ("state", "reviewed", "output"))


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def request():
    def unique(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, "Duplicate request key")
            result[key] = value
        return result
    return json.loads(Path(__file__).with_name("request.json").read_text(), object_pairs_hook=unique)


def checkpoint():
    runs = [r for _, r in pt.jsonl(ROOT / "metadata/run_index.jsonl")
            if r["task_type"] == "daily" and r["status"] == "success"]
    run = max(runs, key=lambda r: pt.timestamp(r["coverage_end"]))
    require(re.fullmatch(r"daily-\d{4}-\d{2}-\d{2}", run["run_id"]), "Unexpected checkpoint name")
    return run


def bound(plan, days):
    require(type(days) is int and 1 <= days <= 14, "span_days must be 1 through 14")
    previous = pt.timestamp(plan["previous_successful_coverage_end"])
    require(pt.timestamp(plan["coverage_start"]) == previous - dt.timedelta(hours=48), "Invalid overlap")
    end = min(pt.timestamp(plan["started_at"]), previous + dt.timedelta(days=days))
    require(end > previous, "Coverage must move forward")
    return pt.utc(end)


def plan_request(req):
    mode = req.get("mode")
    require(mode in ("probe", "collect", "preview", "publish"), "Unknown request")
    latest = checkpoint()
    daily.read_queries()
    daily.prepare(STATE)
    if not (STATE / "plan.json").exists():
        daily.workflow_output(mode="existing")
        return
    plan = daily.read_json(STATE / "plan.json")
    require(plan["previous_successful_coverage_end"] == latest["coverage_end"], "Stale coverage index")
    if mode != "probe":
        require(req.get("day") == plan["day"], "Request day must match today's UTC date")
    if mode in ("collect", "probe"):
        plan["span_days"] = req.get("span_days", 5)
        plan["coverage_end"] = bound(plan, plan["span_days"])
        plan["source_run"] = os.environ["GITHUB_RUN_ID"]
        plan["control_sha"] = os.environ["GITHUB_SHA"]
        daily.write_json(STATE / "plan.json", plan)
    else:
        run = req.get("evidence_run")
        require(type(run) is int and run > 0, "Provide the collection Actions run ID")
        require(isinstance(req.get("scores"), dict), "Provide a scores object")
        daily.workflow_output(evidence_run=run)
    print("PDE_PLAN", pt.dumps({k: plan[k] for k in (
        "run_id", "baseline_commit", "prompt_bundle_sha256", "previous_successful_coverage_end",
        "coverage_start", "coverage_end")}), flush=True)
    daily.workflow_output(mode=mode, latest=latest["run_id"])


def check_evidence(evidence):
    expected = daily.read_queries()
    queries = evidence["queries"]
    require(evidence["status"] == "success" and len(queries) == len(expected)
            and {q["direction"]: q["query"] for q in queries} == expected
            and all(q["status"] == "success" and q["pages"] >= 1 for q in queries),
            "Partial or mismatched collection. Do not advance coverage.")
    require({i for q in queries for i in q["candidate_ids"]} == set(evidence["papers"]), "Incomplete candidate list")


def collect():
    # The repository collector retries once with a 30 s read timeout. Retain its
    # current page, pagination checks and completed directions on a slow feed.
    original_fetch = daily.fetch_page
    original_open = daily.urlopen
    directions = {q: key for key, q in daily.read_queries().items()}

    def fetch(query, offset):
        try:
            return original_fetch(query, offset)
        except HTTPError as error:
            if error.code not in {429, 500, 502, 503, 504}:
                raise
            header = error.headers.get("Retry-After", "20")
            if not header.isdecimal() or int(header) > 120:
                raise
            delay = max(int(header), 20)
        except (TimeoutError, URLError, ConnectionError):
            delay = 12
        print("PDE_RETRY", directions[query], "offset", offset, "delay", delay, flush=True)
        time.sleep(delay)
        try:
            daily.urlopen = lambda request, timeout: original_open(request, timeout=max(75, timeout))
            return original_fetch(query, offset)
        finally:
            daily.urlopen = original_open

    daily.fetch_page = fetch
    try:
        daily.collect(STATE)
    finally:
        daily.fetch_page = original_fetch
    evidence = daily.read_json(STATE / "evidence.json")
    for q in evidence["queries"]:
        print("PDE_QUERY", q["direction"], q["status"], q["pages"], pt.dumps(q.get("error")))
    check_evidence(evidence)
    todo = [p for p in evidence["papers"].values() if "decision" not in p]
    with (STATE / "review.jsonl").open("w", encoding="utf-8") as out:
        for p in todo:
            row = {k: p[k] for k in ("arxiv_id", "title", "url", "abstract", "categories", "discovery_type")}
            print(pt.dumps(row), file=out)
            print("PDE_REVIEW", pt.dumps({k: row[k] for k in ("arxiv_id", "title", "url")}))
    print("PDE_COLLECTED", os.environ["GITHUB_RUN_ID"], len(evidence["papers"]), len(todo))


def assemble(req):
    plan = daily.read_json(REVIEW / "plan.json")
    current = daily.read_json(STATE / "plan.json")
    for key in ("run_id", "day", "paths", "baseline_commit", "prompt_bundle_sha256",
                "previous_successful_coverage_end", "coverage_start"):
        require(plan[key] == current[key], "Collection and main differ at " + key + ". Recollect before publishing.")
    require(plan["source_run"] == str(req["evidence_run"]), "Wrong evidence run")
    require(plan["coverage_end"] == bound(plan, plan["span_days"]), "Wrong coverage bound")
    evidence = daily.read_json(REVIEW / "evidence.json")
    check_evidence(evidence)
    # Keep the four inputs in a separate directory. The write job rechecks them on a fresh main.
    daily.write_json(STATE / "plan.json", plan)
    daily.write_json(STATE / "evidence.json", evidence)
    daily.write_json(STATE / "scores.json", req["scores"])
    daily.write_outputs(STATE)
    paths = plan["paths"]
    record = daily.read_json(ROOT / paths["run"])
    record["collection_run_id"] = plan["source_run"]
    record["review_run_id"] = os.environ["GITHUB_RUN_ID"]
    record["scoring"] = "ChatGPT Scheduled Task"
    end = plan["coverage_end"]
    if pt.timestamp(end) < pt.timestamp(plan["started_at"]):
        note = f"本期分批补查到 {end}，之后的时段尚未覆盖。"
        record["notes"] += " " + note
        path = ROOT / paths["digest"]
        text = path.read_text()
        path.write_text(text.replace("## 本期概览\n", "## 本期概览\n\n" + note + "\n", 1))
    daily.write_json(ROOT / paths["run"], record)
    for params in (["build"], ["check"], ["validate-run", paths["run"]]):
        subprocess.run([sys.executable, "scripts/papertrack.py", *params], check=True)
    daily.git("add", "--intent-to-add", "--", *paths.values())
    daily.git("diff", "--check")
    for relative in paths.values():
        dest = OUTPUT / relative
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / relative, dest)
    print("PDE_VALIDATED", pt.dumps(daily.read_json(STATE / "summary.json")))


if __name__ == "__main__":
    action = sys.argv[1]
    if action == "plan":
        plan_request(request())
    elif action == "collect":
        collect()
    elif action == "assemble":
        assemble(request())
    else:
        raise ValueError("Unknown step")
