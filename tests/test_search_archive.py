"""Offline regression checks for archive searches and packaged skill files."""

import contextlib
import hashlib
import importlib.util
import io
import json
import re
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from http.client import BadStatusLine, HTTPException, IncompleteRead, RemoteDisconnected
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "aoying-capital"
SCRIPT = SKILL / "scripts" / "search_archive.py"
SPEC = importlib.util.spec_from_file_location("search_archive", SCRIPT)
SEARCH = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(SEARCH)


def live_rows():
    return [
        {
            "date_cn": "2026-04-21",
            "text": "止损" if index == 3 else "相邻上下文",
            "contentId": "123",
            "block_index": index,
            "ts_start": f"00:0{index}:00",
            "ts_end": f"00:0{index}:30",
            "replay_page_url": "https://www.binance.com/replay?id=123",
        }
        for index in range(7)
    ]


class IncompleteResponse(io.BytesIO):
    def read(self):
        raise IncompleteRead(b"partial response", 100)


class ArchiveSearchTests(unittest.TestCase):
    def invoke(self, arguments, reader=None):
        if reader is None:
            reader = lambda platform: (platform, live_rows(), "fixture", "digest")
        output = io.StringIO()
        with patch.object(sys, "argv", [str(SCRIPT), *arguments]):
            with patch.object(SEARCH, "read_dataset", side_effect=reader):
                with contextlib.redirect_stdout(output):
                    code = SEARCH.main()
        return code, json.loads(output.getvalue())

    def test_exact_context_exceeds_default_limit(self):
        code, result = self.invoke([
            "--content-id", "123", "--block-index", "3", "--context", "3",
        ])
        self.assertEqual(code, 0)
        self.assertEqual(
            [row["block_index"] for row in result["results"]], list(range(7))
        )

    def test_keyword_keeps_neighboring_context(self):
        _, result = self.invoke([
            "--content-id", "123", "--block-index", "3", "--context", "1",
            "--query", "止损",
        ])
        self.assertEqual(
            [row["block_index"] for row in result["results"]], [2, 3, 4]
        )

    def test_nonexistent_anchor_returns_no_neighbors(self):
        _, result = self.invoke([
            "--content-id", "123", "--block-index", "7", "--context", "1",
        ])
        self.assertEqual(result["results"], [])

    def test_date_filter_and_keyword_limit(self):
        rows = [
            {"date": "2025-01-01", "text": "补涨", "tweetUrl": "https://x.com/old"},
            {"date": "2026-01-01", "text": "补涨", "tweetUrl": "https://x.com/new"},
        ]
        _, result = self.invoke(
            ["--platform", "x", "--query", "补涨", "--since", "2025-06-01", "--limit", "1"],
            reader=lambda platform: (platform, rows, "fixture", "digest"),
        )
        self.assertEqual(len(result["results"]), 1)
        self.assertEqual(result["results"][0]["source_url"], "https://x.com/new")
        self.assertEqual(result["datasets"][0]["source_date_min"], "2025-01-01")

    def test_partial_failure_retains_successful_source(self):
        def reader(platform):
            if platform in SEARCH.X_SOURCES:
                raise RuntimeError("source unavailable")
            return platform, live_rows(), "fixture", "digest"

        code, result = self.invoke(["--platform", "both", "--query", "止损"], reader)
        self.assertEqual(code, 0)
        self.assertFalse(result["complete"])
        self.assertTrue(result["results"])
        self.assertEqual({item["platform"] for item in result["errors"]}, set(SEARCH.X_SOURCES))

    def test_all_sources_failed_returns_nonzero(self):
        def reader(platform):
            raise RuntimeError("source unavailable")

        code, result = self.invoke(["--platform", "both", "--query", "止损"], reader)
        self.assertEqual(code, 1)
        self.assertEqual({item["platform"] for item in result["errors"]}, {*SEARCH.X_SOURCES, "live"})
        self.assertEqual(result["results"], [])

    def test_malformed_mirror_falls_back_with_content_digest(self):
        payload = b'{"date":"2026-01-01","text":"event","tweetUrl":"https://x.com/example/status/1"}\n'
        responses = [io.BytesIO(b"[]\n"), io.BytesIO(payload)]
        with patch.object(SEARCH, "urlopen", side_effect=responses) as opener:
            platform, rows, url, digest = SEARCH.read_dataset("x")
        self.assertEqual(platform, "x")
        self.assertEqual(opener.call_count, 2)
        self.assertIn("raw.githubusercontent.com", url)
        self.assertEqual(rows[0]["text"], "event")
        self.assertEqual(digest, hashlib.sha256(payload).hexdigest())

    def test_incomplete_mirror_read_falls_back_with_content_digest(self):
        payload = b'{"date":"2026-01-01","text":"event","tweetUrl":"https://x.com/example/status/1"}\n'
        responses = [IncompleteResponse(), io.BytesIO(payload)]
        with patch.object(SEARCH, "urlopen", side_effect=responses) as opener:
            platform, rows, url, digest = SEARCH.read_dataset("x")
        self.assertEqual(platform, "x")
        self.assertEqual(
            [call.args[0].full_url for call in opener.call_args_list],
            [base + SEARCH.DATASETS["x"] for base in SEARCH.BASE_URLS],
        )
        self.assertEqual(rows[0]["text"], "event")
        self.assertEqual(url, SEARCH.BASE_URLS[1] + SEARCH.DATASETS["x"])
        self.assertEqual(digest, hashlib.sha256(payload).hexdigest())

    def test_incomplete_mirrors_preserve_other_sources_in_union_search(self):
        post = {"date": "2026-01-01", "text": "止损", "tweetUrl": "https://x.com/i/status/1"}
        replay = {"posts": [{"sgt": "2026-01-02 08:00", "text": "止损 回看",
                              "url": "https://x.com/i/status/2"}]}
        payloads = {
            "x": (json.dumps(post) + "\n").encode(),
            "x_replay": json.dumps(replay).encode(),
            "live": "\n".join(json.dumps(row) for row in live_rows()).encode(),
        }

        def opener(request, **kwargs):
            platform = next(
                platform for platform, path in SEARCH.DATASETS.items()
                if request.full_url.endswith(path)
            )
            return IncompleteResponse() if platform == "x_full" else io.BytesIO(payloads[platform])

        with patch.object(SEARCH, "urlopen", side_effect=opener) as network:
            code, result = self.invoke(
                ["--platform", "both", "--query", "止损"], reader=SEARCH.read_dataset,
            )
        self.assertEqual(code, 0)
        self.assertFalse(result["complete"])
        self.assertEqual({item["platform"] for item in result["datasets"]}, {"x", "x_replay", "live"})
        self.assertEqual({item["platform"] for item in result["results"]}, {"x", "live"})
        self.assertEqual({item.get("dataset") for item in result["results"] if item["platform"] == "x"},
                         {"x", "x_replay"})
        self.assertEqual(len(result["errors"]), 1)
        self.assertEqual(result["errors"][0]["platform"], "x_full")
        for base in SEARCH.BASE_URLS:
            self.assertIn(base + SEARCH.DATASETS["x_full"], result["errors"][0]["message"])
        self.assertIn("IncompleteRead", result["errors"][0]["message"])
        self.assertCountEqual(
            [call.args[0].full_url for call in network.call_args_list],
            [base + SEARCH.DATASETS["x_full"] for base in SEARCH.BASE_URLS]
            + [SEARCH.BASE_URLS[0] + SEARCH.DATASETS[platform] for platform in payloads],
        )

    def test_http_protocol_errors_trigger_mirror_fallback(self):
        payload = b'{"date":"2026-01-01","text":"event","tweetUrl":"https://x.com/example/status/1"}\n'
        errors = (BadStatusLine("invalid status"), RemoteDisconnected("connection closed"),
                  HTTPException("protocol failure"))
        for error in errors:
            with self.subTest(error=type(error).__name__):
                with patch.object(SEARCH, "urlopen", side_effect=[error, io.BytesIO(payload)]) as opener:
                    _, rows, url, _ = SEARCH.read_dataset("x")
                self.assertEqual(opener.call_count, 2)
                self.assertEqual(rows[0]["text"], "event")
                self.assertEqual(url, SEARCH.BASE_URLS[1] + SEARCH.DATASETS["x"])

    def test_healthy_source_only_requests_primary_mirror(self):
        payload = b'{"date":"2026-01-01","text":"event","tweetUrl":"https://x.com/example/status/1"}\n'
        with patch.object(SEARCH, "urlopen", return_value=io.BytesIO(payload)) as opener:
            _, rows, url, _ = SEARCH.read_dataset("x")
        opener.assert_called_once()
        self.assertEqual(opener.call_args.args[0].full_url, SEARCH.BASE_URLS[0] + SEARCH.DATASETS["x"])
        self.assertEqual(rows[0]["text"], "event")
        self.assertEqual(url, SEARCH.BASE_URLS[0] + SEARCH.DATASETS["x"])

    def test_unexpected_download_errors_are_not_hidden_by_fallback(self):
        with patch.object(SEARCH, "urlopen", side_effect=TypeError("unexpected bug")) as opener:
            with self.assertRaisesRegex(TypeError, "unexpected bug"):
                SEARCH.read_dataset("x")
        opener.assert_called_once()

    def test_error_object_and_invalid_source_fields_trigger_fallback(self):
        valid = {"date": "2026-01-01", "text": "event", "tweetUrl": "https://x.com/example/status/1"}
        invalid_rows = [
            {"error": "temporary failure"},
            {**valid, "date": "2026-02-30"},
            {**valid, "text": ["event"]},
            {**valid, "tweetUrl": "not-a-url"},
        ]
        payload = (json.dumps(valid) + "\n").encode()
        for invalid in invalid_rows:
            with self.subTest(row=invalid):
                responses = [io.BytesIO((json.dumps(invalid) + "\n").encode()), io.BytesIO(payload)]
                with patch.object(SEARCH, "urlopen", side_effect=responses) as opener:
                    _, rows, url, _ = SEARCH.read_dataset("x")
                self.assertEqual(opener.call_count, 2)
                self.assertEqual(rows, [valid])
                self.assertIn("raw.githubusercontent.com", url)

    def test_livestream_schema_keeps_supported_ids_and_rejects_invalid_blocks(self):
        valid = live_rows()[0]
        SEARCH.validate_rows([valid], "live")
        SEARCH.validate_rows([{**valid, "contentId": 123}], "live")
        invalid_rows = [
            {**valid, "contentId": "missing"},
            {**valid, "contentId": True},
            {**valid, "block_index": "0"},
            {**valid, "block_index": -1},
            {**valid, "ts_start": None},
            {**valid, "date_cn": "2026-02-30"},
        ]
        for row in invalid_rows:
            with self.subTest(row=row), self.assertRaises(ValueError):
                SEARCH.validate_rows([row], "live")

    def test_invalid_datasets_cannot_report_complete_search(self):
        with patch.object(SEARCH, "urlopen", side_effect=lambda *args, **kwargs: io.BytesIO(b'{"error":"unavailable"}\n')):
            with patch.object(sys, "argv", [str(SCRIPT), "--platform", "both", "--query", "event"]):
                output = io.StringIO()
                with contextlib.redirect_stdout(output):
                    code = SEARCH.main()
        result = json.loads(output.getvalue())
        self.assertEqual(code, 1)
        self.assertFalse(result["complete"])
        self.assertEqual(result["datasets"], [])
        self.assertEqual({item["platform"] for item in result["errors"]}, {*SEARCH.X_SOURCES, "live"})

    def test_invalid_arguments_fail_before_network(self):
        cases = [
            [],
            ["--query", ""],
            ["--query", "test", "--since", "2026-02-30"],
            ["--query", "test", "--until", "2026-02-30"],
            ["--query", "test", "--since", "2026-05-02", "--until", "2026-05-01"],
            ["--query", "test", "--context", "1"],
            ["--content-id", "123", "--block-index", "-1"],
            ["--platform", "x", "--content-id", "123"],
            ["--platform", "x_supplement", "--content-id", "123"],
            ["--platform", "weibo", "--content-id", "123"],
            ["--platform", "interviews", "--content-id", "123"],
            ["--platform", "evidence", "--content-id", "123"],
            ["--query", "test", "--cache-ttl", "-1"],
        ]
        for arguments in cases:
            with self.subTest(arguments=arguments):
                with patch.object(sys, "argv", [str(SCRIPT), *arguments]):
                    with patch.object(SEARCH, "read_dataset") as reader:
                        with contextlib.redirect_stderr(io.StringIO()):
                            with self.assertRaises(SystemExit) as raised:
                                SEARCH.main()
                self.assertEqual(raised.exception.code, 2)
                reader.assert_not_called()

    def test_content_id_without_block_index_sorts_chronologically(self):
        reversed_rows = list(reversed(live_rows()))
        _, result = self.invoke(
            ["--platform", "live", "--content-id", "123", "--limit", "4"],
            reader=lambda platform: (platform, reversed_rows, "fixture", "digest"),
        )
        self.assertEqual([row["block_index"] for row in result["results"]], [0, 1, 2, 3])

    def test_until_filter_distinct_ranking_match_all_and_sort_date(self):
        rows = [
            {"date": "2025-05-01", "text": "止损 止损 止损", "tweetUrl": "https://x.com/1"},
            {"date": "2025-06-01", "text": "止损 与 突破 确认", "tweetUrl": "https://x.com/2"},
            {"date": "2025-07-01", "text": "突破 回踩", "tweetUrl": "https://x.com/3"},
            {"date": "2026-01-01", "text": "止损 突破", "tweetUrl": "https://x.com/4"},
        ]
        reader = lambda platform: (platform, rows, "fixture", "digest")
        _, rel_res = self.invoke(
            ["--platform", "x", "--query", "止损", "突破", "--until", "2025-12-31", "--limit", "3"],
            reader=reader,
        )
        self.assertEqual(
            [row["source_url"] for row in rel_res["results"]],
            ["https://x.com/2", "https://x.com/1", "https://x.com/3"],
        )
        self.assertEqual(rel_res["results"][0]["distinct_hits"], 2)

        _, all_res = self.invoke(
            ["--platform", "x", "--query", "止损", "突破", "--match", "all", "--until", "2025-12-31"],
            reader=reader,
        )
        self.assertEqual([row["source_url"] for row in all_res["results"]], ["https://x.com/2"])

        _, date_res = self.invoke(
            ["--platform", "x", "--query", "止损", "突破", "--until", "2025-12-31", "--sort", "date", "--limit", "2"],
            reader=reader,
        )
        self.assertEqual(
            [row["source_url"] for row in date_res["results"]],
            ["https://x.com/3", "https://x.com/2"],
        )

    def test_excerpt_unicode_alignment_and_truncated_flag(self):
        rows = [
            {
                "date": "2025-06-01",
                "text": "ß" * 120 + "目标Keyword在这里" + "x" * 100,
                "tweetUrl": "https://x.com/1",
            }
        ]
        _, result = self.invoke(
            ["--platform", "x", "--query", "keyword", "--chars", "100"],
            reader=lambda platform: (platform, rows, "fixture", "digest"),
        )
        item = result["results"][0]
        self.assertIn("目标Keyword在这里", item["text"])
        self.assertTrue(item["truncated"])

        short_row = [{"date": "2025-06-01", "text": "x" * 100 + "补涨" + "y" * 20, "tweetUrl": "https://x.com/2"}]
        _, short_res = self.invoke(
            ["--platform", "x", "--query", "补涨", "--chars", "200"],
            reader=lambda platform: (platform, short_row, "fixture", "digest"),
        )
        self.assertEqual(short_res["results"][0]["text"], short_row[0]["text"])
        self.assertFalse(short_res["results"][0]["truncated"])

    def test_dataset_cache_reuse_and_corrupted_fallback(self):
        rows = [{"date": "2026-01-01", "text": "补涨", "tweetUrl": "https://x.com/1"}]
        calls = []

        def reader(platform):
            calls.append(platform)
            return platform, rows, "fixture", "digest123"

        with tempfile.TemporaryDirectory() as tmpdir:
            _, first = self.invoke(
                ["--platform", "x", "--query", "补涨", "--cache", "--cache-dir", tmpdir],
                reader=reader,
            )
            _, second = self.invoke(
                ["--platform", "x", "--query", "补涨", "--cache", "--cache-dir", tmpdir],
                reader=reader,
            )
            self.assertCountEqual(calls, SEARCH.X_SOURCES)
            self.assertEqual(first["datasets"][0]["sha256"], "digest123")
            self.assertEqual(second["results"][0]["source_url"], "https://x.com/1")

            (Path(tmpdir) / "x.json").write_text("{corrupt", encoding="utf-8")
            _, third = self.invoke(
                ["--platform", "x", "--query", "补涨", "--cache", "--cache-dir", tmpdir],
                reader=reader,
            )
            self.assertCountEqual(calls, [*SEARCH.X_SOURCES, "x"])
            self.assertEqual(third["results"][0]["source_url"], "https://x.com/1")

    def test_weibo_interviews_and_all_platform_search(self):
        fixtures = {
            "x_full": [{"date": "2026-12-19 04:54", "text": "周期", "tweetUrl": "https://x.com/thankUcrypto/status/3"}],
            "x_replay": [{"date": "2026-12-09 22:11", "text": "更正", "tweetUrl": "https://x.com/thankUcrypto/status/4"}],
            "x": [{"date": "2026-11-13 02:29", "text": "周期 MA120", "tweetUrl": "https://x.com/thankUcrypto/status/1"}],
            "x_supplement": [{"date": "2023-10-24 16:20", "text": "周期 充提 溢价", "tweetUrl": "https://x.com/thankUcrypto/status/2"}],
            "live": live_rows(),
            "weibo": [{"date": "2023-01-01 00:01", "text": "周期 与 补涨", "sourceUrl": "https://example.com/wb/1"}],
            "interviews": [{"date": "2025-10-13", "text": "周期 盈亏比", "url": "https://x.com/mia_okx/article/1"}],
        }
        _, all_res = self.invoke(
            ["--platform", "all", "--query", "周期", "--limit", "10"],
            reader=lambda platform: (platform, fixtures[platform], f"fixture-{platform}", f"digest-{platform}"),
        )
        self.assertEqual({d["platform"] for d in all_res["datasets"]}, set(SEARCH.DATASETS))
        self.assertEqual(
            {row["platform"] for row in all_res["results"]},
            {"x", "x_supplement", "weibo", "interviews"},
        )
        urls = {row["platform"]: row["source_url"] for row in all_res["results"]}
        self.assertEqual(urls["x_supplement"], "https://x.com/thankUcrypto/status/2")
        self.assertEqual(urls["weibo"], "https://example.com/wb/1")
        self.assertEqual(urls["interviews"], "https://x.com/mia_okx/article/1")

    def test_x_union_keeps_legacy_and_replay_only_posts_in_utc(self):
        primary = {"date": "2026-12-09 23:15", "text": "NVDA 首帖", "tweetUrl": "https://x.com/thankUcrypto/status/1"}
        legacy = {**primary, "text": "NVDA 旧档", "tweetUrl": "https://x.com/thankUcrypto/status/2"}
        replay = {"posts": [
            {"sgt": "2026-12-10 07:15", "text": "NVDA 重复", "url": "https://x.com/i/status/1?s=20"},
            {"sgt": "2026-12-10 06:11", "text": "NVDA 更正", "url": "https://x.com/thankUcrypto/status/3"},
        ], "trades": [{"quotes": [{"text": "NVDA 事后评价"}]}]}
        payloads = {"x_full": [primary], "x": legacy, "x_replay": replay}

        def reader(platform):
            rows = SEARCH.parse_archive(json.dumps(payloads[platform]), platform)
            SEARCH.validate_rows(rows, platform)
            return platform, rows, "fixture", "digest"

        _, result = self.invoke(["--platform", "x", "--query", "NVDA", "--until", "2026-12-09"], reader)
        self.assertEqual(result["match_count"], 3)
        self.assertEqual([d["unique_rows"] for d in result["datasets"]], [1, 1, 1])
        self.assertEqual({r["text"] for r in result["results"]}, {"NVDA 首帖", "NVDA 旧档", "NVDA 更正"})
        self.assertEqual(result["results"][-1]["date"], "2026-12-09 22:11")
        self.assertEqual(result["results"][-1]["timezone"], "UTC")

    def test_invalid_replay_and_full_table_fall_back(self):
        post = {"sgt": "2026-12-10 06:11", "url": "https://x.com/i/status/3", "text": "更正"}
        valid = {"date": "2026-12-09 22:11", "tweetUrl": post["url"], "text": post["text"]}
        for platform, bad, good in (
            ("x_replay", {"trades": []}, {"posts": [post]}),
            ("x_replay", {"posts": [{**post, "sgt": None}]}, {"posts": [post]}),
            ("x_full", {"oops": 1}, [valid]),
            ("x_full", 1, [valid]),
            ("x_supplement", [], {**valid, "date": post["sgt"]}),
        ):
            responses = [io.BytesIO(json.dumps(obj).encode()) for obj in (bad, good)]
            with self.subTest(platform=platform), patch.object(SEARCH, "urlopen", side_effect=responses):
                _, rows, url, _ = SEARCH.read_dataset(platform)
                self.assertEqual(rows, [valid])
                self.assertIn("raw.githubusercontent.com", url)

    def test_partial_x_outage_still_returns_legacy_results(self):
        def reader(platform):
            if platform != "x":
                raise RuntimeError("source unavailable")
            return platform, [{"date": "2026-10-02", "text": "止损", "tweetUrl": "https://x.com/i/status/1"}], "fixture", "digest"

        code, result = self.invoke(["--platform", "x", "--query", "止损"], reader)
        self.assertEqual(code, 0)
        self.assertFalse(result["complete"])
        self.assertEqual(result["results"][0]["dataset"], "x")
        self.assertEqual({e["platform"] for e in result["errors"]}, {"x_full", "x_replay"})

    def test_evidence_is_offline_and_preserves_provenance(self):
        with patch.object(SEARCH, "urlopen") as network:
            code, result = self.invoke(["--platform", "evidence", "--query", "live-giveback-urge", "--cache"])
            network.assert_not_called()
        self.assertEqual(code, 0)
        match = result["results"][0]
        self.assertEqual((match["source_status"], match["source_platform"]), ("skill_summary", "binance_live"))
        self.assertEqual((match["content_id"], match["block_index"]), ("39358752732818", 19))
        self.assertTrue(match["verification"])
        self.assertTrue(match["ts_start"])
        self.assertTrue(match["archive_url"])

    def test_missing_evidence_does_not_fall_back_to_network(self):
        with tempfile.TemporaryDirectory() as root:
            with patch.object(SEARCH, "EVIDENCE_FILE", Path(root) / "missing.json"):
                code, result = self.invoke(["--platform", "evidence", "--query", "BTC"])
        self.assertEqual(code, 1)
        self.assertFalse(result["complete"])
        self.assertEqual(result["errors"][0]["platform"], "evidence")

    def test_short_excerpt_still_contains_the_hit(self):
        self.assertEqual(SEARCH.excerpt("a" * 150 + "BTC" + "b" * 50, ["BTC"], 3), "BTC")

    def test_evidence_search_preserves_original_and_corrected_sources(self):
        code, result = self.invoke([
            "--platform", "evidence", "--query", "NVDA", "更正", "--match", "all",
            "--since", "2026-12-10", "--until", "2026-12-10",
        ])
        self.assertEqual(code, 0)
        self.assertEqual(result["match_count"], 1)
        correction = result["results"][0]
        self.assertEqual(correction["source_url"].split("/")[-1], "2130787552877801525")
        self.assertEqual(correction["related_sources"][0]["source_url"].split("/")[-1], "2130784838894653467")
        self.assertEqual(correction["date"], "2026-12-10 06:11")
        self.assertEqual(correction["timezone"], "UTC+8")

    def test_evidence_exposes_replay_ids_and_community_attribution(self):
        _, result = self.invoke(["--platform", "evidence", "--query", "x-etf-reopen-inventory"])
        self.assertEqual([t["id"] for t in result["results"][0]["replay_trades"]], [11, 13])
        _, result = self.invoke(["--platform", "evidence", "--query", "x-zec-strength-and-capacity"])
        self.assertEqual(result["results"][0]["source_kind"], "community_screenshot")


    def test_evidence_search_exposes_unverified_and_partial_limits(self):
        with patch.object(SEARCH, "urlopen") as network:
            _, result = self.invoke(["--platform", "evidence", "--query", "x-short-vs-top-picking"])
            post = result["results"][0]
            self.assertEqual(post["verification_status"], "unverified")
            self.assertFalse(post["verification_metadata"]["identity_consistent"])
            self.assertTrue(post["verification_note"])
            self.assertEqual(post["citation_scope"]["status"], "quarantined")
            self.assertEqual(post["citation_scope"]["supported_claims"], [])
            _, result = self.invoke(["--platform", "evidence", "--query", "live-wide-stop"])
            audio = result["results"][0]["audio_verification"]
            self.assertEqual(audio["verification_status"], "partially_supported")
            self.assertFalse(audio["manual_listening"])
            self.assertTrue(audio["limitations"])
            _, result = self.invoke(["--platform", "evidence", "--query", "live-giveback-urge"])
            match = result["results"][0]
            self.assertEqual(match["audio_crosscheck"]["date"], "2026-11-30")
            self.assertEqual(match["audio_verification"]["date"], "2026-12-31")
            _, result = self.invoke([
                "--platform", "evidence", "--query", "live-earnings-prepriced-and-fees",
                "--chars", "1",
            ])
            # Citation restrictions must survive even a severely truncated excerpt.
            scope = result["results"][0]["citation_scope"]
            self.assertEqual(scope["status"], "limited")
            self.assertTrue(scope["supported_claims"])
            self.assertTrue(scope["excluded_claims"])
            _, result = self.invoke([
                "--platform", "evidence", "--query", "42U", "--chars", "2000",
            ])
            self.assertTrue(result["results"])
            for item in result["results"]:
                self.assertEqual(item["citation_scope"]["status"], "limited")
                self.assertIn("待核不可引用", item["text"])
            network.assert_not_called()


class PackageTests(unittest.TestCase):
    def test_december_provenance_and_publication_times(self):
        data = json.loads((SKILL / "references/evidence.json").read_text(encoding="utf-8"))
        start, end = data["source_coverage"]["x_december_selection"]
        rows = [r for r in data["records"] if start <= r["source_date"][:10] <= end and r["platform"] == "x"]
        self.assertEqual(len(rows), 21)
        urls = set()
        for record in rows:
            with self.subTest(record=record["id"]):
                self.assertEqual(record["source_timezone"], "UTC+8")
                self.assertEqual(record["archive_key"], record["source_url"].split("/")[-1])
                self.assertIn(record["source_kind"], ("author_post", "author_screenshot", "community_screenshot"))
                self.assertEqual(record["source_url"].startswith("https://x.com/thankUcrypto/"),
                                 record["source_kind"] != "community_screenshot")
                for source in [record, *record.get("related_sources", [])]:
                    url = source["source_url"]
                    urls.add(url)
                    self.assertRegex(url, r"^https://x[.]com/[A-Za-z0-9_]+/status/[0-9]+$")
                    # X post IDs encode the public posting time, not the underlying trade time.
                    ms = (int(url.split("/")[-1]) >> 22) + 1288834974657
                    local = datetime.fromtimestamp(ms / 1000, timezone(timedelta(hours=8)))
                    self.assertEqual(source["source_date"], local.strftime("%Y-%m-%d %H:%M"))
                    if source is not record:
                        self.assertTrue(source["role"].strip())
                for trade in record.get("replay_trades", []):
                    self.assertIn("/seasons/s3/trades.json", record["archive_url"])
                    self.assertTrue(trade["pid"].isdigit())
                    self.assertIn(trade["id"], range(1, data["reading_scope"]["s3_closed_trades_reviewed"] + 1))
        self.assertEqual(len(urls), 38)

    def test_x_timezone_matches_post_id_time(self):
        data = json.loads((SKILL / "references/evidence.json").read_text(encoding="utf-8"))
        untagged = []
        for record in data["records"]:
            if record["platform"] != "x":
                continue
            tz = record.get("source_timezone")
            if tz is None:
                untagged.append(record["id"])
                continue
            with self.subTest(record=record["id"]):
                self.assertIn(tz, ("UTC", "UTC+8"))
                ms = (int(record["archive_key"]) >> 22) + 1288834974657
                offset = timedelta(hours=8 if tz == "UTC+8" else 0)
                local = datetime.fromtimestamp(ms / 1000, timezone.utc) + offset
                self.assertEqual(record["source_date"], local.strftime("%Y-%m-%d %H:%M"))
        self.assertEqual(sorted(untagged), [
            "x-ant-short-drawdown-counterexample",
            "x-asian-session-preprice",
            "x-kline-probability-and-edge",
            "x-pre-event-front-run-and-broker-ls",
            "x-qqq-grid-and-wealth-cap",
        ])

    def test_live_time_fields_use_hhmmss(self):
        data = json.loads((SKILL / "references/evidence.json").read_text(encoding="utf-8"))
        for record in data["records"]:
            if "time_start" not in record and "time_end" not in record:
                continue
            with self.subTest(record=record["id"]):
                for field in ("time_start", "time_end"):
                    self.assertRegex(record[field], r"^\d{2}:\d{2}:\d{2}$")
                self.assertLess(record["time_start"], record["time_end"])
                if record["platform"] == "binance_live":
                    self.assertTrue(record.get("content_id"))
                    self.assertIsInstance(record.get("block_index"), int)

    def test_heading_view_returns_complete_evidence_by_id_or_livestream(self):
        path = SKILL / "references/evidence.md"
        body = path.read_text(encoding="utf-8")
        records = json.loads((SKILL / "references/evidence.json").read_text(encoding="utf-8"))["records"]
        for record in records:
            terms = [record["id"]]
            if record.get("content_id"):
                terms.append(record["content_id"])
            for term in terms:
                with self.subTest(term=term):
                    heading = re.search(r"^## [^\n]*" + re.escape(term) + r"[^\n]*$", body, re.MULTILINE)
                    self.assertIsNotNone(heading)
                    page = body[heading.start():heading.start() + 5500]
                    payload = page.split("```json\n", 1)[1].split("\n```", 1)[0]
                    retrieved = json.loads(payload)
                    self.assertIn(retrieved, records)
                    self.assertTrue(retrieved["source_date"])
                    self.assertTrue(retrieved["source_url"])
                    self.assertTrue(retrieved["verification"])
        spec = importlib.util.spec_from_file_location("build_evidence", SKILL / "scripts/build_evidence.py")
        builder = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(builder)
        self.assertEqual(body, builder.render_evidence({"records": records}))

    def test_skill_metadata_and_evidence(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---\n"))
        self.assertIn("name: aoying-capital", text.split("---", 2)[1])
        self.assertTrue((SKILL / "LICENSE").is_file())
        data = json.loads((SKILL / "references" / "evidence.json").read_text(encoding="utf-8"))
        identifiers = {row["id"] for row in data["records"]}
        self.assertEqual(len(identifiers), len(data["records"]))
        self.assertEqual(len(identifiers), data["reading_scope"]["representative_evidence_records"])
        referenced = set()
        for path in SKILL.rglob("*.md"):
            if path.name == "evidence.md":
                continue
            for identifier in re.findall(
                r"`((?:x|live|radio|interview|weibo|binance)-[a-z0-9-]+)`",
                path.read_text(encoding="utf-8"),
            ):
                self.assertIn(identifier, identifiers, str(path))
                referenced.add(identifier)
        self.assertEqual(referenced, identifiers, f"Unreferenced IDs: {sorted(identifiers - referenced)}")

    def test_documentation_relative_links(self):
        for path in ROOT.rglob("*.md"):
            if ".git" in path.parts:
                continue
            text = path.read_text(encoding="utf-8")
            for target in re.findall(r"\]\(([^)]+)\)", text):
                if target.startswith(("https://", "http://", "#")):
                    continue
                self.assertTrue((path.parent / target).is_file(), f"{path}: {target}")

    def test_skill_version_consistency_and_behavior_cases_schema(self):
        skill_text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        readme_text = (ROOT / "README.md").read_text(encoding="utf-8")
        version_match = re.search(r"版本为\s+(\d+\.\d+\.\d+)", skill_text)
        self.assertIsNotNone(version_match)
        version = version_match.group(1)
        # The skill may be updated on main before a matching release tag exists.
        raw_refs = re.findall(
            r"https://raw[.]githubusercontent[.]com/zz5475/aoying-capital-skill/([^/]+)/skills/aoying-capital/",
            skill_text,
        )
        self.assertEqual(len(raw_refs), 1)
        self.assertIn(raw_refs[0], ("main", f"v{version}"))
        self.assertIn(f"Skill v{version}", readme_text)
        self.assertIn(f"aoying-capital-v{version}.zip", readme_text)
        data = json.loads((SKILL / "references/evidence.json").read_text(encoding="utf-8"))
        for doc in (skill_text, readme_text):
            self.assertIn(data["expanded_date"], doc)
            self.assertIn(f"{len(data['records'])} 条", doc)
            self.assertIn(f"{data['corpus_counts']['x_posts']:,} 条", doc)

        cases_payload = json.loads((ROOT / "tests/behavior_cases.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(cases_payload["cases"]), 10)
        self.assertIn(f"{len(cases_payload['cases'])} 组行为评测", readme_text)
        case_ids = set()
        for case in cases_payload["cases"]:
            self.assertTrue(case["id"])
            self.assertNotIn(case["id"], case_ids)
            case_ids.add(case["id"])
            self.assertTrue(case["prompt"].strip())
            self.assertTrue(case["criteria"])
            self.assertTrue(all(isinstance(item, str) and item.strip() for item in case["criteria"]))


if __name__ == "__main__":
    unittest.main()
