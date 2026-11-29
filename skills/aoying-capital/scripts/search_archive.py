"""Search public Aoying X posts and Binance livestream transcript blocks."""

import argparse
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date as source_date
from hashlib import sha256
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen


DATASETS = {
    "x": "data/platforms/01_x_twitter/x_tweets_curated_3420.jsonl",
    "live": "data/platforms/04_binance_square_lives/binance_lives_transcripts_3337_blocks.jsonl",
}
BASE_URLS = (
    "https://suoha888.github.io/Trader-Archives/thankucrypto/",
    "https://raw.githubusercontent.com/suoha888/Trader-Archives/main/thankucrypto/",
)


def validate_rows(rows, platform):
    if not rows or any(not isinstance(row, dict) for row in rows):
        raise ValueError("Expected a nonempty JSONL dataset of objects.")
    date_field = "date" if platform == "x" else "date_cn"
    url_field = "tweetUrl" if platform == "x" else "replay_page_url"
    text_fields = ("text", date_field, url_field)
    if platform == "live":
        text_fields += ("ts_start", "ts_end")
    for index, row in enumerate(rows, 1):
        if any(not isinstance(row.get(field), str) or not row[field].strip()
               for field in text_fields):
            raise ValueError(f"Row {index} has missing or invalid source fields.")
        source_date.fromisoformat(row[date_field][:10])
        source_url = urlsplit(row[url_field])
        if source_url.scheme not in ("http", "https") or not source_url.hostname:
            raise ValueError(f"Row {index} has an invalid source URL.")
        if platform == "live":
            identifier = row.get("contentId")
            if type(identifier) not in (str, int) or not str(identifier).isdigit():
                raise ValueError(f"Row {index} has an invalid livestream ID.")
            block = row.get("block_index")
            if type(block) is not int or block < 0:
                raise ValueError(f"Row {index} has an invalid block index.")


def read_dataset(platform):
    errors = []
    for base_url in BASE_URLS:
        url = base_url + DATASETS[platform]
        try:
            request = Request(url, headers={"User-Agent": "AoyingSkill/1.0"})
            with urlopen(request, timeout=30) as response:
                payload = response.read()
            content = payload.decode("utf-8-sig")
            rows = [json.loads(line) for line in content.splitlines() if line.strip()]
            validate_rows(rows, platform)
            return platform, rows, url, sha256(payload).hexdigest()
        except (HTTPError, URLError, OSError, UnicodeError, ValueError) as error:
            errors.append(f"{url}: {error}")
    raise RuntimeError(" | ".join(errors))


def excerpt(text, terms, length):
    folded = text.casefold()
    positions = [folded.find(term.casefold()) for term in terms]
    matches = [position for position in positions if position >= 0]
    start = max(0, min(matches, default=0) - 80)
    return text[start : start + length]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--platform", choices=("x", "live", "both"), default="live")
    parser.add_argument("--query", nargs="+", default=[])
    parser.add_argument("--since", help="Earliest source date in YYYY-MM-DD format")
    parser.add_argument("--limit", type=int, default=5,
                        help="Maximum keyword results; exact block windows return all context blocks")
    parser.add_argument("--chars", type=int, default=700)
    parser.add_argument("--content-id", help="Exact Binance livestream contentId")
    parser.add_argument("--block-index", type=int)
    parser.add_argument("--context", type=int, default=0)
    args = parser.parse_args()
    args.query = [term.strip() for term in args.query if term.strip()]
    if args.since:
        try:
            args.since = source_date.fromisoformat(args.since).isoformat()
        except ValueError:
            parser.error("--since must be a valid date in YYYY-MM-DD format.")
    if not args.query and not args.content_id:
        parser.error("Supply --query or --content-id.")
    if args.block_index is not None and not args.content_id:
        parser.error("--block-index requires --content-id.")
    if args.block_index is not None and args.block_index < 0:
        parser.error("--block-index must be nonnegative.")
    if args.context and args.block_index is None:
        parser.error("--context requires --block-index.")
    if args.content_id and args.platform == "x":
        parser.error("--content-id applies to livestream data.")
    if args.limit < 1 or args.chars < 1 or args.context < 0:
        parser.error("--limit and --chars must be positive, and --context must be nonnegative.")
    platforms = list(DATASETS) if args.platform == "both" else [args.platform]
    if args.content_id:
        platforms = ["live"]
    matches = []
    datasets = []
    errors = []
    exact_block_window = args.block_index is not None
    with ThreadPoolExecutor(max_workers=len(platforms)) as pool:
        futures = {platform: pool.submit(read_dataset, platform) for platform in platforms}
        for platform, future in futures.items():
            try:
                platform, rows, dataset_url, digest = future.result()
            except RuntimeError as error:
                errors.append({"platform": platform, "message": str(error)})
                continue
            dates = [row.get("date") or row.get("date_cn", "") for row in rows]
            dates = [date for date in dates if date]
            datasets.append({"platform": platform, "url": dataset_url, "rows": len(rows),
                             "sha256": digest,
                             "source_date_min": min(dates, default=None),
                             "source_date_max": max(dates, default=None)})
            if exact_block_window and not any(
                str(row.get("contentId", "")) == args.content_id
                and row.get("block_index") == args.block_index for row in rows
            ):
                continue
            for row in rows:
                date = row.get("date") or row.get("date_cn", "")
                text = row.get("text", "")
                if args.since and date[:10] < args.since:
                    continue
                if args.content_id and str(row.get("contentId", "")) != args.content_id:
                    continue
                block_index = row.get("block_index")
                if args.block_index is not None:
                    if block_index is None or abs(block_index - args.block_index) > args.context:
                        continue
                folded = text.casefold()
                score = sum(folded.count(term.casefold()) for term in args.query)
                if args.query and score == 0 and not exact_block_window:
                    continue
                matches.append({
                    "platform": platform,
                    "date": date,
                    "source_url": row.get("tweetUrl") or row.get("replay_page_url"),
                    "content_id": row.get("contentId"),
                    "block_index": block_index,
                    "ts_start": row.get("ts_start"),
                    "ts_end": row.get("ts_end"),
                    "source_status": "third_party_archive",
                    "score": score,
                    "text": excerpt(text, args.query, args.chars),
                    "text_chars_total": len(text),
                })
    if exact_block_window:
        matches.sort(key=lambda row: row["block_index"])
    else:
        matches.sort(key=lambda row: (row["score"], row["date"]), reverse=True)
    print(json.dumps({
        "datasets": datasets,
        "errors": errors,
        "complete": not errors,
        "match_count": len(matches),
        "results": matches if exact_block_window else matches[: args.limit],
    }, ensure_ascii=False, indent=2))
    return 0 if datasets else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (RuntimeError, KeyError, TypeError) as error:
        print(f"Archive search failed: {error}", file=sys.stderr)
        sys.exit(1)
