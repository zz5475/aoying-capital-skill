"""Generate a heading-based evidence view for webpage tools with find support."""

import argparse
import json
import re
from pathlib import Path


SKILL = Path(__file__).resolve().parents[1]

PLATFORM_LABELS = {
    "x": "X",
    "binance_live": "直播",
    "binance_radio": "电台",
    "binance_square": "广场",
    "official_interview": "访谈",
    "weibo": "微博",
}

SOURCE_KINDS = {
    "author_post": "本人发言",
    "author_screenshot": "本人晒图",
    "community_screenshot": "社区转发图",
}

TOPIC_GROUPS = (
    (
        "事件预期与消息延续",
        (
            "x-event-cycle",
            "x-tsla-doge",
            "live-direct-event",
            "live-event-timing",
            "radio-news-continuation",
            "live-listing-conditions",
            "live-session-pattern",
            "x-data-day-cross-asset-exit",
            "x-weekend-and-catchup-drop",
            "x-nvda-peer-earnings-preprice",
            "x-nvda-leadership-and-sentiment",
            "live-earnings-prepriced-and-fees",
            "x-asian-session-preprice",
            "x-merger-relative-winner",
            "interview-okx1-kline-and-event-decay",
            "radio-macro-coefficient-and-entry",
            "x-mstr-credit-and-satoshi-paradox",
            "x-pre-event-front-run-and-broker-ls",
            "x-etf-reopen-inventory",
            "x-short-catalyst-timeframe",
        ),
    ),
    (
        "价格确认、行情状态与止损离场",
        (
            "x-rightside-reversal",
            "x-t0-correction",
            "x-low-volatility",
            "live-dynamic-exit",
            "live-stop-without-reverse",
            "live-withdraw-stop",
            "live-wide-stop",
            "live-confidence-claim",
            "x-regime-and-cost-basis",
            "radio-judgment-components",
            "x-short-vs-top-picking",
            "x-no-short-without-weakness",
            "x-ath-staggered-tp",
            "x-cycle-ma120-discipline",
            "weibo-chart-outside-work",
            "x-kline-probability-and-edge",
            "x-wlfi-spiral-liquidation-short",
            "x-evolution-and-leverage-diagnosis",
            "x-event-bottom-and-breadth",
            "x-nvda-stop-and-conviction",
            "x-btc-target-versus-exit",
        ),
    ),
    (
        "强势标的、补涨演变与板块强弱",
        (
            "x-catchup-conditional",
            "x-catchup-expiry",
            "x-catchup-revision",
            "live-strongest",
            "live-sector-weakness",
            "x-path-dependence-and-ceiling",
            "x-nvda-chip-cost-basis-dip",
            "x-kol-filter-no-traders",
            "interview-okx1-listing-and-smallcap-path",
            "x-zec-strength-and-capacity",
            "x-zec-exit-ant-switch",
        ),
    ),
    (
        "盘口深度、产品口径、资金费与估值供给",
        (
            "x-spot-futures-pricing",
            "live-depth-and-instrument",
            "live-hedged-short",
            "live-funding-interpretation",
            "live-funding-premium-context",
            "live-stale-close-premium",
            "x-exchange-data-fields",
            "live-execution-costs",
            "x-price-versus-supply",
            "live-supply-metric-check",
            "x-new-token-conditions",
            "live-capacity-refusal",
            "x-capacity-and-influence",
            "x-long-short-ratio-squeeze",
            "weibo-negative-basis-and-tiering",
            "x-cross-exchange-transfer-friction",
            "radio-batch-vs-allin",
            "x-grid-black-swan-risk",
            "x-msci-cross-market-pitfall",
            "radio-follower-liquidity-ethics",
            "x-liquidation-orderbook-shorting",
            "x-position-ratio-by-price",
            "x-nvda-spread-correction",
            "x-order-size-breakeven",
            "x-magma-premium-and-funding",
            "x-hedge-leg-break",
        ),
    ),
    (
        "杠杆倍数、风险预算与成本盈亏",
        (
            "x-risk-budget",
            "x-low-leverage-origin",
            "x-low-leverage-trade-review",
            "x-challenge-account-start",
            "live-leverage-reference",
            "live-pyramiding-loss-review",
            "live-breakeven-net-loss",
            "binance-profile-posts",
            "interview-okx-ev-and-capital",
            "radio-compound-vs-rolling",
            "x-a9-qqq-allocation",
            "interview-okx2-top-traders-and-sense",
            "x-qqq-grid-and-wealth-cap",
            "x-ant-reduction-and-collateral",
            "x-leverage-switch-and-notional",
            "x-copy-loss-denominators",
            "x-ant-second-stop",
            "x-custody-and-recovery",
        ),
    ),
    (
        "情绪控制、浮盈回吐与利润出金",
        (
            "live-giveback-urge",
            "live-withdraw-profit",
            "x-withdraw-and-drawdown",
            "x-position-bias-and-positioning",
            "x-ant-short-drawdown-counterexample",
            "x-btc-reentry-after-stop",
            "x-zec-wrong-account",
            "x-magma-round-trips",
            "x-magma-attention-budget",
        ),
    ),
)


def validate_topic_coverage(records):
    record_ids = {record["id"] for record in records}
    if len(record_ids) != len(records):
        raise ValueError("Duplicate evidence IDs.")
    grouped_ids = set()
    for group_name, ids in TOPIC_GROUPS:
        unknown = [identifier for identifier in ids if identifier not in record_ids]
        if unknown:
            raise ValueError(f"Topic group '{group_name}' references unknown IDs: {unknown}")
        grouped_ids.update(ids)
    missing = sorted(record_ids - grouped_ids)
    if missing:
        raise ValueError(f"Records missing from TOPIC_GROUPS: {missing}")


def validate_markdown_references(records):
    record_ids = {record["id"] for record in records}
    for path in [SKILL / "SKILL.md", *(SKILL / "references").glob("*.md")]:
        if path.name == "evidence.md" or not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        unknown = [
            identifier
            for identifier in re.findall(r"`((?:x|live|radio|interview|weibo|binance)-[a-z0-9-]+)`", text)
            if identifier not in record_ids
        ]
        if unknown:
            raise ValueError(f"{path.name} references unknown evidence IDs: {unknown}")


def format_catalog_meta(record):
    date_part = (record.get("source_date") or record.get("retrieved_date") or "日期待核实")[:10]
    platform = PLATFORM_LABELS.get(record.get("platform"), record.get("platform") or "未知来源")
    content_id = record.get("content_id")
    source_tag = f"{platform} {content_id}" if content_id else platform
    if "source_kind" in record:
        source_tag += " · " + SOURCE_KINDS[record["source_kind"]]
    return f"[{date_part} · {source_tag}]"


def citation_label(record):
    scope = record.get("citation_scope", {}).get("status")
    if scope == "quarantined":
        return "【隔离待核】"
    if scope == "limited":
        return "【限可支持范围】"
    return ""


def render_evidence(data):
    validate_topic_coverage(data["records"])
    sections = [
        "# 证据索引",
        "每个二级标题对应一条完整证据，包含证据编号、来源日期，直播条目另含直播 ID。"
        "网页工具可用 find 定位标题，随后读取完整 JSON 条目。"
        "原始记录见 [evidence.json](evidence.json)。标有 UTC 或 UTC+8 的条目分别按该时区标注主帖发布时间，截图转发条目保留来源日期；"
        "成交时间另见条目正文。引用前读取 citation_scope、verification 和适用的 audio_verification。"
        "【隔离待核】只作查找线索，【限可支持范围】只转述 supported_claims；excluded_claims 不作已核事实。",
        "## 主题分组索引",
    ]
    for group_name, ids in TOPIC_GROUPS:
        joined = "、".join(f"`{identifier}`" for identifier in ids)
        sections.append(f"- **{group_name}**：{joined}")
    sections.append("## 主题目录")
    for record in data["records"]:
        sections.append(f"- `{record['id']}` {format_catalog_meta(record)} {citation_label(record)}{record['summary']}")
    for record in data["records"]:
        title_parts = [record["id"]]
        if record.get("content_id"):
            title_parts.append(str(record["content_id"]))
        title_parts.append(record.get("source_date") or "日期待核实")
        if record.get("source_timezone"):
            title_parts.append(record["source_timezone"])
        sections.append("## " + " · ".join(title_parts))
        if citation_label(record):
            sections.append(citation_label(record) + " 先按 citation_scope 确认可引用范围；原索引日期和链接不因此获得核验。")
        if "source_kind" in record:
            links = [f"[{SOURCE_KINDS[record['source_kind']]}]({record['source_url']})"]
            for source in record.get("related_sources", []):
                links.append(f"[{source['role']}]({source['source_url']})")
            if record.get("replay_trades"):
                numbers = "、".join(str(t["id"]) for t in record["replay_trades"])
                links.append(f"[S3 第 {numbers} 笔]({record['archive_url']})")
            sections.append(" · ".join(links))
        sections.append("```json\n" + json.dumps(record, ensure_ascii=False, indent=2) + "\n```")
    return "\n\n".join(sections) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check the generated view without rewriting it")
    args = parser.parse_args()
    data = json.loads((SKILL / "references/evidence.json").read_text(encoding="utf-8"))
    if len(data["records"]) != data["reading_scope"]["representative_evidence_records"]:
        parser.exit(1, "Evidence count does not match reading_scope.\n")
    validate_markdown_references(data["records"])
    expected = render_evidence(data)
    output = SKILL / "references/evidence.md"
    if args.check:
        if not output.is_file() or output.read_text(encoding="utf-8") != expected:
            parser.exit(1, "Evidence view is out of date. Run build_evidence.py.\n")
    else:
        output.write_bytes(expected.encode("utf-8"))
    print(f"Evidence view contains {len(data['records'])} complete records.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
