#!/usr/bin/env python3
"""Collect, assemble and publish a scoped PDE-FM daily digest."""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import datetime as dt
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

import papertrack

ROOT = papertrack.ROOT
REPO = "https://github.com/dreamchaserxzq/research_paper_track"
XML = {
    "atom": "http://www.w3.org/2005/Atom",
    "search": "http://a9.com/-/spec/opensearch/1.1/",
    "arxiv": "http://arxiv.org/schemas/atom",
}
PAGE_SIZE = 100
MAX_PAGES = 50
DIRECTIONS = {
    "A": "基座架构与预训练", "B": "数据、基准与缩放规律",
    "C": "下游泛化与适配", "D": "AI 求解 PDE",
}
SCORE_KEYS = ("score_relevance", "score_generality", "score_innovation")
SUMMARY_KEYS = ("contribution_summary", "method_summary", "research_relation", "limitations")
COMPARISON_KEYS = ("representation", "conditioning", "pretraining", "evaluation",
                   "training_pdes", "evaluation_pdes", "generalization_axes")
UTILITY = {"core_model", "data_evaluation", "diagnostic", "transferable_method", "extended_reading"}


def now():
    return papertrack.utc(dt.datetime.now(dt.timezone.utc).replace(microsecond=0))


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def verify_origin():
    url = git("remote", "get-url", "origin")
    if url.removesuffix(".git") != REPO or git("branch", "--show-current") != "main":
        raise ValueError(f"expected {REPO} on main, got {url}")
    return url


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def workflow_output(**values):
    if target := os.environ.get("GITHUB_OUTPUT"):
        with open(target, "a", encoding="utf-8") as stream:
            for name, value in values.items():
                print(f"{name}={value}", file=stream)


def paths_for(day):
    return {
        "digest": f"digests/PDE-FM-日报-{day.replace('-', '')}.md",
        "run": f"metadata/runs/daily-{day}.json",
        "inbox": f"metadata/inbox/daily-{day}.jsonl",
        "log": "run_log.md",
    }


def prepare(state):
    remote = verify_origin()
    started = now()
    day, run_id = started[:10], f"daily-{started[:10]}"
    paths = paths_for(day)
    if (ROOT / paths["run"]).is_file():
        previous = read_json(ROOT / paths["run"])
        papertrack.validate_run(previous)
        if previous["run_id"] == run_id and previous["status"] == "success" and (
            previous.get("digest_path") == paths["digest"] and (ROOT / paths["digest"]).is_file()
        ):
            print(f"Already published: {paths['digest']} and {paths['run']}")
            workflow_output(existing="true", day=day)
            return
    if any((ROOT / paths[name]).exists() for name in ("run", "digest", "inbox")):
        raise ValueError("inconsistent same-day artifacts on main; reconcile those files before retrying")
    coverage = json.loads(subprocess.check_output(
        [sys.executable, "scripts/papertrack.py", "coverage", "--task", "daily",
         "--at", started, "--overlap-hours", "48"], cwd=ROOT, text=True,
    ))
    plan = {
        "run_id": run_id, "day": day, "started_at": started, "baseline_commit": git("rev-parse", "HEAD"),
        "prompt_bundle_sha256": read_json(ROOT / "metadata/prompt_manifest.json")["bundle_sha256"],
        "origin": remote, "paths": paths, **coverage,
    }
    state.mkdir(exist_ok=True)
    write_json(state / "plan.json", plan)
    print(f"{run_id} covers {coverage['coverage_start']} to {coverage['coverage_end']} (UTC)")
    workflow_output(existing="false", day=day, date_compact=day.replace("-", ""), baseline=plan["baseline_commit"])


def read_queries():
    text = (ROOT / "docs/TAXONOMY.md").read_text(encoding="utf-8")
    match = re.search(r"<!-- daily-arxiv-queries -->\s*```json\s*(.*?)\s*```", text, re.S)
    if not match:
        raise ValueError("arXiv queries missing from docs/TAXONOMY.md")
    queries = json.loads(match[1])
    if set(queries) != set(DIRECTIONS) or not all(isinstance(q, str) and q.strip() for q in queries.values()):
        raise ValueError("the taxonomy must define arXiv queries A through D")
    return queries


def fetch_page(query, offset):
    params = urlencode({"search_query": query, "start": offset, "max_results": PAGE_SIZE,
                        "sortBy": "lastUpdatedDate", "sortOrder": "descending"})
    request = Request(f"https://export.arxiv.org/api/query?{params}", headers={"User-Agent": f"PDEPaperTrack/1.0 (+{REPO})"})
    for attempt in range(4):
        time.sleep(3)
        try:
            with urlopen(request, timeout=30) as response:
                data = response.read(8_000_001)
                if len(data) > 8_000_000:
                    raise ValueError("arXiv page exceeded 8 MB")
                return ET.fromstring(data)
        except HTTPError as error:
            if attempt == 3 or error.code not in {429, 500, 502, 503, 504}:
                raise
            retry_after = error.headers.get("Retry-After", "") if error.headers else ""
            delay = int(retry_after) if retry_after.isdecimal() else 10 * (2 ** attempt)
            if delay > 120:
                raise
            time.sleep(delay)
        except (URLError, TimeoutError):
            if attempt == 3:
                raise
            time.sleep(10 * (2 ** attempt))


def atom(entry, name):
    return " ".join(entry.findtext(name, default="", namespaces=XML).split())


def parse_paper(entry, submitted, updated, checked):
    versioned = atom(entry, "atom:id").split("/abs/")[-1]
    ident = papertrack.normalize_arxiv(versioned)
    title, abstract = atom(entry, "atom:title"), atom(entry, "atom:summary")
    author_nodes = entry.findall("atom:author", XML)
    authors = [atom(author, "atom:name") for author in author_nodes]
    if not ident or not title or not abstract or not authors or not all(authors):
        raise ValueError(f"incomplete Atom metadata for {versioned}")
    return {
        "arxiv_id": ident, "doi": papertrack.normalize_doi(atom(entry, "arxiv:doi")),
        "title": title, "authors": authors, "abstract": abstract,
        "affiliations": sorted({atom(author, "arxiv:affiliation") for author in author_nodes} - {""}) or None,
        "categories": [e.attrib["term"] for e in entry.findall("atom:category", XML)],
        "url": f"https://arxiv.org/abs/{versioned}", "submitted_at": papertrack.utc(submitted),
        "updated_at": papertrack.utc(updated), "discovered_at": checked,
    }


def query_arxiv(direction, query, plan, papers):
    lower = papertrack.timestamp(plan["coverage_start"])
    upper = papertrack.timestamp(plan["coverage_end"])
    record = {"direction": direction, "query": query, "source": "arxiv", "status": "success", "error": None,
              "candidate_ids": [], "pages": 0, "sort": "lastUpdatedDate descending"}
    checked_versions = set()
    previous_update = None
    try:
        for offset in range(0, PAGE_SIZE * MAX_PAGES, PAGE_SIZE):
            feed = fetch_page(query, offset)
            entries = feed.findall("atom:entry", XML)
            if any("/api/errors" in atom(e, "atom:id") for e in entries):
                raise ValueError("arXiv returned an Atom error entry")
            total = int(atom(feed, "search:totalResults"))
            if int(atom(feed, "search:startIndex")) != offset or (not entries and offset < total):
                raise ValueError("arXiv returned an incomplete page")
            record["pages"] += 1
            checked = now()
            for entry in entries:
                updated = papertrack.timestamp(atom(entry, "atom:updated"))
                version = atom(entry, "atom:id")
                if version in checked_versions or (previous_update is not None and updated > previous_update):
                    raise ValueError("arXiv page order changed during retrieval")
                checked_versions.add(version)
                previous_update = updated
                if updated < lower:
                    return record
                submitted = papertrack.timestamp(atom(entry, "atom:published"))
                if submitted > updated or updated > papertrack.timestamp(checked):
                    raise ValueError(f"invalid Atom date order for {version}")
                if lower <= submitted <= upper or lower <= updated <= upper:
                    paper = parse_paper(entry, submitted, updated, checked)
                    ident = paper["arxiv_id"]
                    if ident not in record["candidate_ids"]:
                        record["candidate_ids"].append(ident)
                    if ident not in papers or updated > papertrack.timestamp(papers[ident]["updated_at"]):
                        papers[ident] = paper
            if offset + len(entries) >= total:
                return record
            if len(entries) != PAGE_SIZE:
                raise ValueError("arXiv returned a short page before the window was covered")
        raise ValueError(f"page limit {MAX_PAGES} reached before the window was covered")
    except (OSError, ValueError, KeyError, ET.ParseError) as error:
        record.update(status="failed", error=f"{type(error).__name__}: {error}"[:500])
        return record


def classify(papers, plan):
    aliases = defaultdict(dict)
    for _, item in papertrack.jsonl(ROOT / "metadata/papers.jsonl"):
        for kind, identifiers in item["identifier_aliases"].items():
            for ident in identifiers:
                aliases[kind, ident][item["paper_id"]] = item
    last_version = {}
    for _, run in papertrack.jsonl(ROOT / "metadata/run_index.jsonl"):
        if run["task_type"] == "daily" and run["status"] == "success":
            for candidate in run["candidates"]:
                ident, updated = candidate.get("arxiv_id"), candidate.get("updated_at")
                if ident and updated:
                    last_version[ident] = max(last_version.get(ident, ""), papertrack.utc(papertrack.timestamp(updated)))
    doi_counts = Counter(p["doi"] for p in papers.values() if p["doi"])
    for ident, paper in papers.items():
        doi = paper["doi"]
        matches = aliases["arxiv", ident] | aliases["doi", doi]
        known = next(iter(matches.values()), None)
        known_dois = known["identifier_aliases"]["doi"] if known else []
        paper["discovery_type"] = ("new" if plan["coverage_start"] <= paper["submitted_at"] <= plan["coverage_end"]
                                   else "backfill")
        if (len(matches) > 1 or doi_counts[doi] > 1 or (known and known["arxiv_id"] not in (None, ident))
                or (doi and known_dois and doi not in known_dois)):
            paper["unresolved_doi"] = doi
            paper.update(doi=None, decision="pending", reason="arXiv ID 与 DOI 对应关系存在歧义，待人工核对。")
        elif known and known["selected_for_digest"]:
            updated = paper["updated_at"]
            if (max(last_version.get(ident, ""), paper["submitted_at"]) < updated
                    and plan["coverage_start"] <= updated <= plan["coverage_end"]):
                paper.update(discovery_type="version_update", decision="excluded",
                             reason="已入选论文在窗口内有新的 arXiv 版本记录，单列更新。")
            else:
                paper.update(decision="excluded", reason="历史日报已入选。")
        else:
            paper["known"] = bool(known)


def collect(state):
    plan = read_json(state / "plan.json")
    papers = {}
    queries = [query_arxiv(direction, query, plan, papers) for direction, query in read_queries().items()]
    classify(papers, plan)
    successes = sum(query["status"] == "success" for query in queries)
    status = "success" if successes == len(queries) else "degraded" if successes or papers else "failed"
    write_json(state / "evidence.json", {"queries": queries, "papers": papers, "status": status})
    count = sum("decision" not in paper for paper in papers.values())
    print(f"arXiv status={status}, {successes}/{len(queries)} queries, {len(papers)} candidates, {count} to score")
    workflow_output(needs_model=str(bool(count)).lower(), retrieval_status=status)


def assessment(paper, scores):
    item = scores[paper["arxiv_id"]]
    direction = item.get("direction", "")
    if not re.fullmatch(r"[ABCD](?:/[ABCD])*", direction) or len(set(direction.split("/"))) != len(direction.split("/")):
        raise ValueError(f"invalid direction for {paper['arxiv_id']}")
    details = {key: item[key] for key in SCORE_KEYS}
    if any(type(value) is not int or not 0 <= value <= limit
           for value, limit in zip(details.values(), (4, 3, 3))):
        raise ValueError(f"invalid scores for {paper['arxiv_id']}")
    total = sum(details.values())
    reason = item["reason"]
    if not isinstance(reason, str) or not reason.strip():
        raise ValueError(f"missing score rationale for {paper['arxiv_id']}")
    utility = item.get("research_utility", [])
    if not isinstance(utility, list) or not all(mark in UTILITY for mark in utility):
        raise ValueError(f"invalid research utility for {paper['arxiv_id']}")
    if total >= 7 and (not utility or any(not isinstance(item.get(key), str) or not item[key].strip()
                                        for key in SUMMARY_KEYS)):
        raise ValueError(f"selected paper needs summaries and research utility: {paper['arxiv_id']}")
    return {
        **{key: item.get(key) for key in SUMMARY_KEYS + COMPARISON_KEYS},
        **details, "score_scheme": "daily-v1", "score_total": total, "score_reason": reason,
        "direction": direction, "daily_directions": direction.split("/"), "research_utility": utility,
        "decision": "selected" if total >= 7 else "excluded", "appendix": item.get("appendix") is True,
    }


def paper_event(plan, paper, recorded_at):
    names = ("arxiv_id", "doi", "title", "authors", "submitted_at", "updated_at")
    fields = {key: paper.get(key) for key in names}
    fields["reading_status"] = "abstract_checked"
    selected = paper["decision"] == "selected"
    event_type = "discovery" if selected and not paper["known"] else "assessment"
    if selected:
        fields.update({key: paper[key] for key in SCORE_KEYS + SUMMARY_KEYS + COMPARISON_KEYS + (
            "score_scheme", "score_total", "score_reason", "daily_directions", "research_utility")})
    if event_type == "discovery":
        fields["status"] = "preprint"
    event = {
        "event_id": f"{plan['run_id']}:{paper['arxiv_id']}:{event_type}",
        "event_type": event_type, "recorded_at": recorded_at, "paper": fields, "selected": selected,
        "evidence": [{"kind": "arxiv_abstract", "url": paper["url"], "checked_at": paper["discovered_at"]}],
    }
    papertrack.validate_event(event)
    return event


def one_line(value):
    return " ".join(value.split()).replace("[", "［").replace("]", "］")


def report(plan, run, papers):
    picked = [p for p in papers if p["decision"] == "selected"]
    updates = [p for p in papers if p["discovery_type"] == "version_update"]
    new = sum(p["discovery_type"] == "new" for p in picked)
    counts = f"候选 {len(papers)} 篇，窗口内新增 {new} 篇，历史补录 {len(picked) - new} 篇，版本更新 {len(updates)} 篇"
    coverage = f"{run['coverage_start']} 至 {run['coverage_end']}（UTC）"
    previous = run["previous_successful_coverage_end"]
    window_note = f"承接上次成功覆盖终点 {previous}，含 48 小时重叠。" if previous else "首次使用过去 48 小时建立覆盖基线。"
    parts = [
        "# PDE 基座大模型论文日报", "", f"{plan['day']} · {plan['run_id']}", "",
        "## 本期概览", "", f"- 本次实际查询窗口为 {coverage}。{window_note}",
        f"- {counts}。实际收集数量来自运行记录，文献总体规模未知。",
        f"- 检索状态为 `{run['status']}`。依据 arXiv 摘要与元数据评分，全文、代码和正式发表状态待核。",
        f"- [结构化运行记录](../{plan['paths']['run']})", "",
    ]
    for direction, name in DIRECTIONS.items():
        parts.extend([f"## 方向 {direction} · {name}", ""])
        selected = [p for p in picked if p["direction"].split("/")[0] == direction]
        if not selected:
            parts.extend(["本期无入选。", ""])
        for p in sorted(selected, key=lambda item: (-item["score_total"], item["arxiv_id"])):
            affiliations = "、".join(p["affiliations"] or ["机构待核"])
            parts.extend([
                f"📄 {one_line(p['title'])}", f"- 链接：{p['url']}",
                f"- 作者与机构为 {one_line('、'.join(p['authors']))}（{one_line(affiliations)}）。",
                f"- 分类标签：{p['direction']} | {', '.join(p['categories'])}",
                f"- 核心贡献：{one_line(p['contribution_summary'])}",
                f"- 方法与数据。{one_line(p['method_summary'])}",
                f"- 与 PDE 基座大模型研究的关联：{one_line(p['research_relation'])}",
                f"- 局限。{one_line(p['limitations'])}",
                f"- 研究用途为 `{', '.join(p['research_utility'])}`，核验程度为 `abstract_checked`。",
                f"- 评分：{p['score_total']}/10（相关度 {p['score_relevance']}，"
                f"通用性 {p['score_generality']}，创新性 {p['score_innovation']}）。{one_line(p['score_reason'])}", "",
            ])
    parts.extend(["## 已有论文更新", ""])
    parts.extend(f"- [{one_line(p['title'])}]({p['url']}) 的版本更新时间为 {p['updated_at']}。" for p in updates)
    if not updates:
        parts.append("本期无。")
    parts.extend(["", "## 附录 · 未入选但值得关注", ""])
    appendix = [p for p in papers if p.get("appendix") and p["decision"] == "excluded" and "score_total" in p]
    parts.extend(f"- [{one_line(p['title'])}]({p['url']})，{p['direction']}，{p['score_total']}/10。"
                 f"{one_line(p['score_reason'])}" for p in appendix)
    if not appendix:
        parts.append("本期无。")
    parts.extend(["", "## 来源与检索异常", ""])
    for query in run["queries"]:
        parts.append(f"- arXiv 方向 {query['direction']} 返回 {len(query['candidate_ids'])} 个去重候选 ID，"
                     f"读取 {query['pages']} 页，状态为 `{query['status']}`。"
                     + (one_line(query["error"]) if query["error"] else ""))
    return "\n".join(parts) + "\n", counts


def write_outputs(state):
    plan = read_json(state / "plan.json")
    evidence = read_json(state / "evidence.json")
    papers = evidence["papers"]
    expected = {ident for ident, paper in papers.items() if "decision" not in paper}
    scores = read_json(state / "scores.json") if expected else {}
    if not isinstance(scores, dict) or scores.keys() != expected:
        raise ValueError("model output must contain exactly the candidate IDs requiring scores")
    for ident in sorted(expected):
        paper = papers[ident]
        paper.update(assessment(paper, scores))
        prefix = "由窗口内版本发现较早提交的论文。 " if paper["discovery_type"] == "backfill" else ""
        paper["reason"] = prefix + paper["score_reason"]
    finished = now()
    paths = plan["paths"]
    candidate_keys = ("arxiv_id", "doi", "submitted_at", "updated_at", "discovered_at",
                      "decision", "reason", "discovery_type", "score_scheme", *SCORE_KEYS, "score_total", "unresolved_doi")
    run = {
        **{key: plan[key] for key in ("run_id", "started_at", "coverage_start", "coverage_end",
                                    "previous_successful_coverage_end", "baseline_commit", "prompt_bundle_sha256")},
        "task_type": "daily", "completed_at": finished, "status": evidence["status"], "queries": evidence["queries"],
        "candidates": [{key: p[key] for key in candidate_keys if key in p} for p in papers.values()],
        "digest_path": paths["digest"], "notes": "arXiv API A–D 四方向分页，按摘要核验。未执行补充网页检索。",
    }
    counts = papertrack.validate_run(run)
    events = [paper_event(plan, p, finished) for p in papers.values()
              if p["decision"] == "selected" or p["discovery_type"] == "version_update"]
    digest, summary = report(plan, run, list(papers.values()))
    for name in ("digest", "run", "inbox"):
        path = ROOT / paths[name]
        if path.exists() or path.is_symlink():
            raise ValueError(f"refusing to replace {paths[name]}")
    write_json(ROOT / paths["run"], run)
    (ROOT / paths["inbox"]).write_text("".join(papertrack.dumps(event) + "\n" for event in events), encoding="utf-8")
    (ROOT / paths["digest"]).write_text(digest, encoding="utf-8")
    with (ROOT / paths["log"]).open("a", encoding="utf-8") as stream:
        print(f"\n## {plan['run_id']}\n\n{run['coverage_start']} 至 {run['coverage_end']}（UTC）。"
              f"{summary}。检索状态为 `{run['status']}`。"
              f"[日报]({paths['digest']}) · [运行记录]({paths['run']})", file=stream)
    write_json(state / "summary.json", {"run_id": plan["run_id"], "coverage_start": run["coverage_start"],
               "coverage_end": run["coverage_end"], "status": run["status"], **counts})
    print(summary)


def git_paths(*args):
    raw = subprocess.check_output(["git", *args, "-z"], cwd=ROOT)
    return {os.fsdecode(part) for part in raw.split(b"\0") if part}


def publish(day, baseline, artifacts):
    verify_origin()
    git("fetch", "origin", "--prune")
    if baseline != git("rev-parse", "HEAD") or baseline != git("rev-parse", "origin/main"):
        raise ValueError("main moved after search; generate again against the current registry")
    paths = paths_for(dt.date.fromisoformat(day).isoformat())
    run = read_json(artifacts / paths["run"])
    papertrack.validate_run(run)
    if (run["status"], run["run_id"], run.get("digest_path"), run.get("baseline_commit")) != (
        "success", f"daily-{day}", paths["digest"], baseline,
    ):
        raise ValueError("artifact is not a successful daily run for this baseline")
    for name, relative in paths.items():
        source, dest = artifacts / relative, ROOT / relative
        if not source.is_file() or source.is_symlink() or dest.is_symlink() or (dest.exists() and name != "log"):
            raise ValueError(f"invalid publication input: {relative}")
        if name == "log" and not source.read_bytes().startswith(dest.read_bytes()):
            raise ValueError("run log can only be appended")
        dest.write_bytes(source.read_bytes())
    for args in (("build",), ("check",), ("validate-run", paths["run"])):
        subprocess.run([sys.executable, "scripts/papertrack.py", *args], cwd=ROOT, check=True)
    git("diff", "--check")
    allowed = set(paths.values()) | papertrack.outputs(ROOT).keys()
    changed = git_paths("diff", "--name-only", "--no-renames") | git_paths("ls-files", "--others", "--exclude-standard")
    if changed - allowed:
        raise ValueError(f"unexpected files in publish job: {sorted(changed - allowed)}")
    subprocess.run([
        sys.executable, "scripts/publish.py", "publish", "--message", f"Daily PDE-FM digest {day}",
        "--files", *sorted(changed),
    ], cwd=ROOT, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state", type=Path, default=ROOT / ".papertrack-daily")
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("prepare", "collect", "write"):
        commands.add_parser(name)
    sender = commands.add_parser("publish")
    sender.add_argument("--day", required=True)
    sender.add_argument("--baseline", required=True)
    sender.add_argument("--artifacts", type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.command == "publish":
            publish(args.day, args.baseline, args.artifacts)
        else:
            {"prepare": prepare, "collect": collect, "write": write_outputs}[args.command](args.state)
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
