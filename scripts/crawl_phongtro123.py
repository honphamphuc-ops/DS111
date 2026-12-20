"""Collect public TP.HCM room listing facts from Phongtro123 HTML."""

import argparse
import csv
import json
import re
import time
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from html import unescape
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from urllib.robotparser import RobotFileParser

import httpx
from unidecode import unidecode


ORIGIN = "https://phongtro123.com"
LIST_URL = f"{ORIGIN}/tinh-thanh/ho-chi-minh"
USER_AGENT = "DS111-project-research/1.0"
LOCAL_TZ = timezone(timedelta(hours=7))

HEADING = re.compile(r"<h3\b[^>]*>\s*<a\b[^>]*\bhref=[\"']([^\"']+)[\"'][^>]*>(.*?)</h3\s*>", re.I | re.S)
LIST_ID = re.compile(r"-pr(\d+)\.html$")
PRICE = re.compile(r"(?<!\d)(\d{1,3}(?:\.\d{3})+|\d+(?:[,.]\d+)?)\s*(triệu|nghìn|ngàn|đồng|đ)\s*/\s*tháng", re.I)
AREA = re.compile(r"(?<!\d)(\d+(?:[,.]\d+)?)\s*m\s*(?:²|2)(?!\d)", re.I)
LOCATION = re.compile(r"<a\b[^>]*\bclass=[\"']text-body[\"'][^>]*>(.*?)</a>", re.I | re.S)
SUMMARY = re.compile(r"<p\b[^>]*\bclass=[\"'][^\"']*\bline-clamp-2\b[^\"']*[\"'][^>]*>(.*?)</p>", re.I | re.S)
TIME = re.compile(r"<time\b([^>]*)>(.*?)</time>", re.I | re.S)
TIME_ATTR = re.compile(r"\b(datetime|title)=[\"']([^\"']+)[\"']", re.I)

ROOM = re.compile(r"\b(?:phong tro|nha tro|cho thue phong|thue phong|phong cho thue|phong (?:dep|gac|full|moi|gia re|cao cap|tien nghi))\b")
EXCLUDE = re.compile(r"\b(?:ky tuc xa|ktx|sleepbox|o ghep|tim nguoi|sang nhuong|nguyen can|can ho|chung cu|mat bang|van phong|studio|homestay|thue theo ngay|pass phong)\b")
AMENITIES = {
    "furnished_mention": r"noi that|full nt",
    "air_conditioner_mention": r"may lanh|dieu hoa",
    "loft_mention": r"gac|gac lung",
    "private_bathroom_mention": r"wc rieng|toilet rieng|tolet rieng|ve sinh rieng",
    "parking_mention": r"cho de xe|bai xe|gui xe|giu xe|ham de xe|ham xe",
    "balcony_mention": r"ban cong|bancol",
    "kitchen_mention": r"ke bep|bep rieng|tu bep",
    "washer_mention": r"may giat",
    "fridge_mention": r"tu lanh",
    "free_hours_mention": r"gio giac tu do|khong gioi han gio giac",
}
AMENITIES = {key: re.compile(rf"\b(?:{pattern})\b") for key, pattern in AMENITIES.items()}

FIELDS = [
    "source_id", "price_vnd_month", "area_m2", "district_raw", "posted_at_source",
    "posted_label", "room_scope", *AMENITIES, "data_field_count", "needs_range_review",
    "list_page", "collected_at",
]


def plain(html):
    return " ".join(unescape(re.sub(r"<[^>]+>", " ", html)).split())


def words(text):
    return re.sub(r"[^a-z0-9]+", " ", unidecode(text).lower()).strip()


def parse_price(match):
    amount, unit = match.groups()
    if unit.lower() == "triệu":
        return int(Decimal(amount.replace(",", ".")) * 1_000_000)
    if unit.lower() in ("nghìn", "ngàn"):
        return int(Decimal(amount.replace(",", ".")) * 1_000)
    return int(Decimal(amount.replace(".", "").replace(",", "")))


def parse_time(block):
    tag = TIME.search(block)
    if not tag:
        return "", ""
    date_fields = dict(TIME_ATTR.findall(tag[1]))
    label = plain(tag[2])
    for value in (date_fields.get("datetime", ""), date_fields.get("title", ""), label):
        try:
            posted = datetime.fromisoformat(value)
        except ValueError:
            match = re.search(r"(\d{1,2}:\d{2})\s*,?\s*(\d{1,2}/\d{1,2}/\d{4})", value)
            if not match:
                continue
            try:
                posted = datetime.strptime(f"{match[2]} {match[1]}", "%d/%m/%Y %H:%M")
            except ValueError:
                continue
        if posted.tzinfo is None:
            posted = posted.replace(tzinfo=LOCAL_TZ)
        return posted.isoformat(), label
    return "", label


def parse_list(html, page, collected_at):
    headings = list(HEADING.finditer(html))
    rows = []
    observed_ids = set()
    scope_count = 0
    for index, heading in enumerate(headings):
        listing_url = urlsplit(urljoin(ORIGIN, unescape(heading[1])))
        listing_id = LIST_ID.search(listing_url.path)
        if listing_url.netloc != "phongtro123.com" or not listing_id:
            continue
        listing_id = listing_id[1]
        observed_ids.add(listing_id)
        title_text = words(plain(heading[2]))
        if not ROOM.search(title_text) or EXCLUDE.search(title_text):
            continue
        scope_count += 1
        end = headings[index + 1].start() if index + 1 < len(headings) else len(html)
        block = html[heading.end():min(end, heading.end() + 5500)]
        summary = SUMMARY.search(block)
        prefix = plain(block[:summary.start()] if summary else block)[:220]
        price = PRICE.search(prefix)
        area = AREA.search(prefix)
        location = LOCATION.search(block)
        if not price or not area or not location or price.start() > area.start():
            continue
        place = plain(location[1])
        if not re.search(r",\s*(?:TP\.?\s*)?Hồ Chí Minh\s*$", place, re.I):
            continue
        district = place.rsplit(",", maxsplit=1)[0].strip()
        size = Decimal(area[1].replace(",", "."))
        rent = parse_price(price)
        if not district or not (rent > 0 and size > 0):
            continue
        posted, label = parse_time(block)
        text = f"{title_text} {words(plain(summary[1])) if summary else ''}"
        mentions = {key: "mentioned" if pattern.search(text) else "" for key, pattern in AMENITIES.items()}
        # Count price, area, district and room clue, plus an observed date and amenity mentions.
        data_fields = 4 + bool(posted) + sum(bool(value) for value in mentions.values())
        rows.append({
            "source_id": listing_id, "price_vnd_month": rent, "area_m2": str(size),
            "district_raw": district, "posted_at_source": posted, "posted_label": label,
            "room_scope": "title_candidate", **mentions, "data_field_count": data_fields,
            "needs_range_review": not (500_000 <= rent <= 15_000_000 and 8 <= size <= 80),
            "list_page": page, "collected_at": collected_at,
        })
    return {"page": page, "listed": len(headings), "observed_ids": sorted(observed_ids), "scope_count": scope_count, "rows": rows}


def write_csv(destination, rows, target):
    pending = destination.with_suffix(".csv.tmp")
    with pending.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(list(rows.values())[:target])
    pending.replace(destination)


def add_rows(result, rows):
    before = len(rows)
    for row in result["rows"]:
        rows.setdefault(row["source_id"], row)
    return len(rows) - before


def collect(args):
    destination = Path("data/interim/phongtro123_room_candidates.csv")
    checkpoints = Path("data/raw/phongtro123/list_checkpoints")
    checkpoints.mkdir(parents=True, exist_ok=True)
    destination.parent.mkdir(parents=True, exist_ok=True)
    rows = {}
    seen_pages = set()
    page = 1
    while (path := checkpoints / f"page_{page:04d}.json").is_file():
        result = json.loads(path.read_text(encoding="utf-8"))
        add_rows(result, rows)
        seen_pages.add(tuple(result["observed_ids"]))
        page += 1
    print(f"Resume at page {page}, {len(rows)} unique candidates", flush=True)
    if len(rows) >= args.target or page > args.max_pages:
        if rows:
            write_csv(destination, rows, args.target)
        return

    try:
        with httpx.Client(timeout=15, follow_redirects=False, headers={"User-Agent": USER_AGENT}) as client:
            response = client.get(f"{ORIGIN}/robots.txt")
            response.raise_for_status()
            robots = RobotFileParser()
            robots.parse(response.text.splitlines())
            delay = max(args.delay, robots.crawl_delay(USER_AGENT) or 0)
            while page <= args.max_pages and len(rows) < args.target:
                url = LIST_URL if page == 1 else f"{LIST_URL}?page={page}"
                if not robots.can_fetch(USER_AGENT, url):
                    print(f"Stopped at page {page}: robots.txt disallows this URL", flush=True)
                    break
                time.sleep(delay)
                response = client.get(url)
                if response.status_code != 200 or "text/html" not in response.headers.get("content-type", ""):
                    print(f"Stopped at page {page}: HTTP {response.status_code}", flush=True)
                    break
                result = parse_list(response.text, page, datetime.now(LOCAL_TZ).isoformat(timespec="seconds"))
                signature = tuple(result["observed_ids"])
                if not signature or signature in seen_pages:
                    reason = "no listing IDs in HTML" if not signature else "listing IDs repeat an earlier page"
                    print(f"Stopped at page {page}: {reason}", flush=True)
                    break
                seen_pages.add(signature)
                path = checkpoints / f"page_{page:04d}.json"
                pending = path.with_suffix(".tmp")
                pending.write_text(json.dumps(result, ensure_ascii=False), encoding="utf-8")
                pending.replace(path)
                added = add_rows(result, rows)
                if page <= 3 or page % 10 == 0:
                    print(f"Page {page}: {len(signature)} listings, +{added} candidates; total {len(rows)}", flush=True)
                if page % 10 == 0:
                    write_csv(destination, rows, args.target)
                page += 1
    except httpx.HTTPError as error:
        print(f"Stopped at page {page}: {error}", flush=True)
    finally:
        if rows:
            write_csv(destination, rows, args.target)
        print(f"Finished with {min(len(rows), args.target)} unique candidates after {page - 1} pages", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=int, default=5000)
    parser.add_argument("--max-pages", type=int, default=600)
    parser.add_argument("--delay", type=float, default=1.0)
    args = parser.parse_args()
    if args.target < 1 or args.max_pages < 1 or args.delay < 1.0:
        parser.error("target and max-pages must be positive, and delay must be at least 1 second")
    collect(args)


if __name__ == "__main__":
    main()
