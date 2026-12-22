"""Keep a record of what each version of the chain's software offers.

    python scripts/runtimes.py --out facts/runtimes.json            starts from the record on the site
    python scripts/runtimes.py --out facts/runtimes.json --from facts/runtimes.json

Each version is recorded once, the first time it is seen, with what it offers (scripts/chain.py,
surface): stored items and their defaults, constants and their values, calls. The weekly review
(scripts/weekly_review.py) compares each new version with the one before. The run that publishes
the site (.github/workflows/publish.yml, every Monday and after every change) publishes the record
at facts/runtimes.json on the site; a version live for a shorter time than between two runs is not
recorded. A node that does not answer leaves the record as it was. If the record on the site cannot
be read (three tries), nothing is written and the step fails: the site published then has no record,
the next run starts a new one, and the weekly review says where it starts.
"""
import argparse
import datetime
import json
import os
import sys
import time
import urllib.error
import urllib.request

from book import SITE_URL

KEEP = 8  # versions kept; about 41 KB each (version 600)


def earlier(source: str | None) -> list:
    """The versions recorded so far: none if no record exists yet. Raises if one exists but cannot be read."""
    if source:
        if not os.path.exists(source):
            return []
        with open(source, encoding="utf-8") as file:
            record = json.load(file)
    else:
        request = urllib.request.Request(SITE_URL.rstrip("/") + "/facts/runtimes.json",
                                         headers={"User-Agent": "bittensor-book-checks/1.0"})
        for attempt in range(1, 4):
            try:
                with urllib.request.urlopen(request, timeout=30) as response:
                    record = json.load(response)
                break
            except urllib.error.HTTPError as error:
                if error.code == 404:
                    return []  # nothing published yet
                if attempt == 3:
                    raise
            except (OSError, ValueError):  # no answer, or not a record
                if attempt == 3:
                    raise
            time.sleep(10 * attempt)
    return [entry for entry in record["versions"] if isinstance(entry, dict) and "version" in entry]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", required=True)
    parser.add_argument("--from", dest="source")
    options = parser.parse_args()

    try:
        versions = earlier(options.source)
    except Exception as error:
        print(f"The record on the site could not be read, so nothing is written: {error!r}")
        return 1
    try:
        from chain import Chain

        chain = Chain()
        if all(entry["version"] != chain.runtime for entry in versions):
            when = datetime.datetime.fromtimestamp(chain.timestamp / 1000, datetime.timezone.utc)
            versions.append({"version": chain.runtime, "first_seen": f"{when.day} {when:%B %Y}",
                             "first_seen_at": when.isoformat(timespec="seconds"), "block": chain.block,
                             "surface": chain.surface()})
            print(f"Recorded software version {chain.runtime}, first seen at block {chain.block:,}.")
        else:
            print(f"Software version {chain.runtime} is already recorded.")
    except Exception as error:
        print(f"The node did not answer; the record is kept as it was: {error}")
    if versions:
        with open(options.out, "w", encoding="utf-8") as out:
            json.dump({"versions": versions[-KEEP:]}, out, separators=(",", ":"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
