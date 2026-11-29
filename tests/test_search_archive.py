"""Offline regression checks for archive searches and packaged skill files."""

import contextlib
import hashlib
import importlib.util
import io
import json
import re
import sys
import unittest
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
            if platform == "x":
                raise RuntimeError("source unavailable")
            return platform, live_rows(), "fixture", "digest"

        code, result = self.invoke(["--platform", "both", "--query", "止损"], reader)
        self.assertEqual(code, 0)
        self.assertFalse(result["complete"])
        self.assertTrue(result["results"])
        self.assertEqual(result["errors"][0]["platform"], "x")

    def test_all_sources_failed_returns_nonzero(self):
        def reader(platform):
            raise RuntimeError("source unavailable")

        code, result = self.invoke(["--platform", "both", "--query", "止损"], reader)
        self.assertEqual(code, 1)
        self.assertEqual(len(result["errors"]), 2)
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
        self.assertEqual(len(result["errors"]), 2)

    def test_invalid_arguments_fail_before_network(self):
        cases = [
            [],
            ["--query", ""],
            ["--query", "test", "--since", "2026-02-30"],
            ["--query", "test", "--context", "1"],
            ["--content-id", "123", "--block-index", "-1"],
            ["--platform", "x", "--content-id", "123"],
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


class PackageTests(unittest.TestCase):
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
                    self.assertIn("source_date", retrieved)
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
        for path in SKILL.rglob("*.md"):
            for identifier in re.findall(
                r"`((?:x|live|radio)-[a-z0-9-]+)`",
                path.read_text(encoding="utf-8"),
            ):
                self.assertIn(identifier, identifiers, str(path))

    def test_documentation_relative_links(self):
        for path in ROOT.rglob("*.md"):
            if ".git" in path.parts:
                continue
            text = path.read_text(encoding="utf-8")
            for target in re.findall(r"\]\(([^)]+)\)", text):
                if target.startswith(("https://", "http://", "#")):
                    continue
                self.assertTrue((path.parent / target).is_file(), f"{path}: {target}")


if __name__ == "__main__":
    unittest.main()
