import sys
import unittest
from email.message import Message
from pathlib import Path
from unittest.mock import call, patch
from urllib.error import HTTPError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import daily_digest as daily


class Response:
    def __enter__(self):
        return self

    def __exit__(self, *_):
        return False

    def read(self, _):
        return b"<feed />"


def rate_limited(retry_after=None):
    headers = Message()
    if retry_after is not None:
        headers["Retry-After"] = retry_after
    return HTTPError("https://export.arxiv.org/api/query", 429, "Too Many Requests", headers, None)


class DailyDigestRetries(unittest.TestCase):
    @patch.object(daily.time, "sleep")
    @patch.object(daily, "urlopen")
    def test_fetch_page_retries_rate_limits_with_bounded_backoff(self, urlopen, sleep):
        urlopen.side_effect = [rate_limited("5"), rate_limited("invalid"), Response()]

        feed = daily.fetch_page("all:PDE", 0)

        self.assertEqual(feed.tag, "feed")
        self.assertEqual(urlopen.call_count, 3)
        self.assertEqual(sleep.call_args_list, [call(3), call(5), call(3), call(20), call(3)])

    @patch.object(daily.time, "sleep")
    @patch.object(daily, "urlopen")
    def test_fetch_page_stops_after_retry_limit(self, urlopen, sleep):
        urlopen.side_effect = rate_limited("1")

        with self.assertRaises(HTTPError):
            daily.fetch_page("all:PDE", 0)

        self.assertEqual(urlopen.call_count, 4)
        self.assertEqual(sleep.call_count, 7)


if __name__ == "__main__":
    unittest.main()
