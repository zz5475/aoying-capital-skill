"""Generate a heading-based evidence view for webpage tools with find support."""

import argparse
import json
from pathlib import Path


SKILL = Path(__file__).resolve().parents[1]


def render_evidence(data):
    sections = [
        "# 证据索引",
        "每个二级标题对应一条完整证据，包含证据编号、直播 ID 和来源日期。"
        "网页工具可用 find 定位标题，随后读取完整 JSON 条目。"
        "原始记录见 [evidence.json](evidence.json)。",
        "## 主题目录",
    ]
    for record in data["records"]:
        sections.append(f"- `{record['id']}` {record['summary']}")
    for record in data["records"]:
        title_parts = [record["id"]]
        if record.get("content_id"):
            title_parts.append(str(record["content_id"]))
        title_parts.append(record.get("source_date") or "日期待核实")
        sections.append("## " + " · ".join(title_parts))
        sections.append("```json\n" + json.dumps(record, ensure_ascii=False, indent=2) + "\n```")
    return "\n\n".join(sections) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check the generated view without rewriting it")
    args = parser.parse_args()
    data = json.loads((SKILL / "references/evidence.json").read_text(encoding="utf-8"))
    expected = render_evidence(data)
    output = SKILL / "references/evidence.md"
    if args.check:
        if not output.is_file() or output.read_text(encoding="utf-8") != expected:
            parser.exit(1, "Evidence view is out of date. Run build_evidence.py.\n")
    else:
        output.write_text(expected, encoding="utf-8")
    print(f"Evidence view contains {len(data['records'])} complete records.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
