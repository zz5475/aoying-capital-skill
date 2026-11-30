"""Search public Aoying X posts, Binance livestream transcripts, Weibo posts, and interviews."""

import argparse
import json
import re
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import date as source_date
from hashlib import sha256
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen


DATASETS = {
    "x": "data/platforms/01_x_twitter/x_tweets_curated_3420.jsonl",
    "x_supplement": "data/platforms/01_x_twitter/x_tweets_supplement_recovered.jsonl",
    "live": "data/platforms/04_binance_square_lives/binance_lives_transcripts_3337_blocks.jsonl",
    "weibo": "data/platforms/02_weibo/weibo_exclusive_943.jsonl",
    "interviews": "data/platforms/03_interviews/interviews_4_units.jsonl",
}
DATE_FIELDS = {
    "x": "date",
    "x_supplement": "date",
    "live": "date_cn",
    "weibo": "date",
    "interviews": "date",
}
URL_FIELDS = {
    "x": "tweetUrl",
    "x_supplement": "tweetUrl",
    "live": "replay_page_url",
    "weibo": "sourceUrl",
    "interviews": "url",
}
BASE_URLS = (
    "https://suoha888.github.io/Trader-Archives/thankucrypto/",
    "https://raw.githubusercontent.com/suoha888/Trader-Archives/main/thankucrypto/",
)
DEFAULT_CACHE_TTL = 3600
DEFAULT_CACHE_DIR = Path(tempfile.gettempdir()) / "aoying_capital_archive_cache"


def validate_rows(rows, platform):
    if not rows or any(not isinstance(row, dict) for row in rows):
        raise ValueError("Expected a nonempty JSONL dataset of objects.")
    date_field = DATE_FIELDS[platform]
    url_field = URL_FIELDS[platform]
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


def load_dataset(platform, cache_ttl=0, cache_dir=None):
    if cache_ttl <= 0:
        return read_dataset(platform)
    root = Path(cache_dir) if cache_dir else DEFAULT_CACHE_DIR
    cache_file = root / f"{platform}.json"
    if cache_file.is_file():
        try:
            if time.time() - cache_file.stat().st_mtime <= cache_ttl:
                cached = json.loads(cache_file.read_text(encoding="utf-8"))
                rows = cached["rows"]
                validate_rows(rows, platform)
                return platform, rows, cached["url"], cached["sha256"]
        except (OSError, ValueError, KeyError, TypeError):
            try:
                cache_file.unlink(missing_ok=True)
            except OSError:
                pass
    platform, rows, url, digest = read_dataset(platform)
    try:
        root.mkdir(parents=True, exist_ok=True)
        temp_file = root / f"{platform}.{time.time_ns()}.tmp"
        temp_file.write_text(
            json.dumps({"url": url, "sha256": digest, "rows": rows}, ensure_ascii=False),
            encoding="utf-8",
        )
        temp_file.replace(cache_file)
    except OSError:
        pass
    return platform, rows, url, digest


def compile_terms(unique_terms):
    return [re.compile(re.escape(term), re.IGNORECASE) for term in unique_terms]


def slice_excerpt(text, terms_or_patterns, length):
    if len(text) <= length:
        return text, False
    patterns = (
        terms_or_patterns
        if terms_or_patterns and isinstance(terms_or_patterns[0], re.Pattern)
        else compile_terms(terms_or_patterns)
    )
    positions = []
    for pattern in patterns:
        found = pattern.search(text)
        if found:
            positions.append(found.start())
    start = min(max(0, min(positions, default=0) - 80), len(text) - length)
    end = start + length
    return text[start:end], True


def excerpt(text, terms, length):
    snippet, _ = slice_excerpt(text, terms, length)
    return snippet


def count_term_hits(text, terms_or_patterns):
    patterns = (
        terms_or_patterns
        if terms_or_patterns and isinstance(terms_or_patterns[0], re.Pattern)
        else compile_terms(terms_or_patterns)
    )
    total_hits = 0
    distinct_hits = 0
    for pattern in patterns:
        hits = len(pattern.findall(text))
        if hits:
            distinct_hits += 1
            total_hits += hits
    return distinct_hits, total_hits


def parse_date_arg(parser, value, flag):
    if not value:
        return None
    try:
        return source_date.fromisoformat(value).isoformat()
    except ValueError:
        parser.error(f"{flag} must be a valid date in YYYY-MM-DD format.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--platform",
        choices=("x", "x_supplement", "live", "both", "weibo", "interviews", "all"),
        default="live",
    )
    parser.add_argument("--query", nargs="+", default=[])
    parser.add_argument("--since", help="Earliest source date in YYYY-MM-DD format")
    parser.add_argument("--until", help="Latest source date in YYYY-MM-DD format")
    parser.add_argument("--match", choices=("any", "all"), default="any",
                        help="Match any query term (default) or require all distinct terms")
    parser.add_argument("--sort", choices=("relevance", "date"), default="relevance",
                        help="Sort keyword matches by relevance (default) or newest date")
    parser.add_argument("--limit", type=int, default=5,
                        help="Maximum keyword results; exact block windows return all context blocks")
    parser.add_argument("--chars", type=int, default=700)
    parser.add_argument("--content-id", help="Exact Binance livestream contentId")
    parser.add_argument("--block-index", type=int)
    parser.add_argument("--context", type=int, default=0)
    parser.add_argument("--cache", action="store_true",
                        help="Reuse a 1-hour temporary local cache for repeated queries")
    parser.add_argument("--cache-ttl", type=int, default=None,
                        help="Override cache TTL in seconds (0 disables cache)")
    parser.add_argument("--cache-dir", help="Custom directory for dataset cache")
    args = parser.parse_args()
    args.query = [term.strip() for term in args.query if term.strip()]
    query_terms = []
    seen_folded = set()
    for term in args.query:
        folded = term.casefold()
        if folded not in seen_folded:
            seen_folded.add(folded)
            query_terms.append(term)
    args.since = parse_date_arg(parser, args.since, "--since")
    args.until = parse_date_arg(parser, args.until, "--until")
    if args.since and args.until and args.since > args.until:
        parser.error("--since must not be later than --until.")
    if not args.query and not args.content_id:
        parser.error("Supply --query or --content-id.")
    if args.block_index is not None and not args.content_id:
        parser.error("--block-index requires --content-id.")
    if args.block_index is not None and args.block_index < 0:
        parser.error("--block-index must be nonnegative.")
    if args.context and args.block_index is None:
        parser.error("--context requires --block-index.")
    if args.content_id and args.platform in ("x", "x_supplement", "weibo", "interviews"):
        parser.error("--content-id applies to livestream data.")
    if args.limit < 1 or args.chars < 1 or args.context < 0:
        parser.error("--limit and --chars must be positive, and --context must be nonnegative.")
    if args.cache_ttl is not None and args.cache_ttl < 0:
        parser.error("--cache-ttl must be nonnegative.")
    cache_ttl = args.cache_ttl if args.cache_ttl is not None else (DEFAULT_CACHE_TTL if args.cache else 0)
    if args.platform == "both":
        platforms = ["x", "live"]
    elif args.platform == "all":
        platforms = list(DATASETS)
    else:
        platforms = [args.platform]
    if args.content_id:
        platforms = ["live"]
    compiled_terms = compile_terms(query_terms)
    matches = []
    datasets = []
    errors = []
    exact_block_window = args.block_index is not None
    with ThreadPoolExecutor(max_workers=len(platforms)) as pool:
        futures = {
            platform: pool.submit(load_dataset, platform, cache_ttl, args.cache_dir)
            for platform in platforms
        }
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
                if args.until and date[:10] > args.until:
                    continue
                if args.content_id and str(row.get("contentId", "")) != args.content_id:
                    continue
                block_index = row.get("block_index")
                if args.block_index is not None:
                    if block_index is None or abs(block_index - args.block_index) > args.context:
                        continue
                distinct_hits, score = count_term_hits(text, compiled_terms)
                if args.query and not exact_block_window:
                    if score == 0:
                        continue
                    if args.match == "all" and distinct_hits < len(query_terms):
                        continue
                snippet, truncated = slice_excerpt(text, compiled_terms, args.chars)
                matches.append({
                    "platform": platform,
                    "date": date,
                    "source_url": row.get(URL_FIELDS[platform]),
                    "content_id": row.get("contentId"),
                    "block_index": block_index,
                    "ts_start": row.get("ts_start"),
                    "ts_end": row.get("ts_end"),
                    "source_status": "third_party_archive",
                    "distinct_hits": distinct_hits,
                    "score": score,
                    "truncated": truncated,
                    "text": snippet,
                    "text_chars_total": len(text),
                })
    if exact_block_window or (args.content_id and not args.query):
        matches.sort(key=lambda row: row["block_index"])
    elif args.sort == "date":
        matches.sort(key=lambda row: (row["date"], row["distinct_hits"], row["score"]), reverse=True)
    else:
        matches.sort(key=lambda row: (row["distinct_hits"], row["score"], row["date"]), reverse=True)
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
