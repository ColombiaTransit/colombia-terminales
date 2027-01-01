#!/usr/bin/env python3
"""Read the public dispatch dataset and emit distinct terminal names as CSV.

This is evidence of reported operations, not a register of authorized terminals.
No repository data is modified; redirect stdout to a separate research snapshot.
"""
import argparse
import csv
from datetime import date
import json
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

API = "https://www.datos.gov.co/resource/eh75-8ah6.json"
LIMIT = 1000


def fetch(params):
    url = API + "?" + urlencode(params)
    for attempt in range(4):
        try:
            request = Request(url, headers={"Accept": "application/json",
                                            "User-Agent": "ColombiaTransit-terminal-research/1.0"})
            with urlopen(request, timeout=60) as response:
                rows = json.load(response)
            if not isinstance(rows, list):
                raise ValueError("Unexpected Socrata response (expected array)")
            return rows
        except HTTPError as exc:
            if exc.code not in {429, 500, 502, 503, 504} or attempt == 3:
                raise
            delay = 2 ** (attempt + 1)
            retry_after = exc.headers.get("Retry-After", "")
            if retry_after.isdigit():
                delay = max(delay, min(120, int(retry_after)))
            time.sleep(delay)
        except (URLError, TimeoutError):
            if attempt == 3:
                raise
            time.sleep(2 ** (attempt + 1))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", required=True, type=date.fromisoformat)
    parser.add_argument("--end", required=True, type=date.fromisoformat,
                        help="Exclusive end date")
    args = parser.parse_args()
    if args.end <= args.start:
        parser.error("--end must be later than --start")
    params = {
        "$select": "terminal,count(*) as record_count,min(fecha_despacho) as first_report,max(fecha_despacho) as last_report",
        "$where": (f"terminal is not null AND fecha_despacho >= '{args.start.isoformat()}T00:00:00' "
                   f"AND fecha_despacho < '{args.end.isoformat()}T00:00:00'"),
        "$group": "terminal",
        "$order": "terminal ASC",
        "$limit": str(LIMIT),
    }
    rows = fetch(params)
    if len(rows) >= LIMIT:
        raise RuntimeError("Result limit reached; narrow the period before exporting")
    if not rows:
        raise RuntimeError("No matching rows; check source coverage and date window")
    keys = ("terminal", "record_count", "first_report", "last_report")
    names = set()
    for row in rows:
        if not isinstance(row, dict) or set(keys) - row.keys():
            raise ValueError("Unexpected result fields")
        if not row["terminal"] or row["terminal"] in names:
            raise ValueError("Missing or repeated terminal name")
        names.add(row["terminal"])
    writer = csv.DictWriter(sys.stdout, fieldnames=keys, extrasaction="ignore", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)


if __name__ == "__main__":
    main()
