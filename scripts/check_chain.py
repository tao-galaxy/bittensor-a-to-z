"""Check the protocol facts the book states against the live chain.

    python scripts/check_chain.py                 reads the chain (no key, no account) and checks every fact
    python scripts/check_chain.py --offline       only checks facts/checks.yml and the sentences it names
    python scripts/check_chain.py --status facts/status.json
                                                  also saves the results; the site shows them
    python scripts/check_chain.py --changed-since origin/main
                                                  for a pull request: a rule that no longer holds
                                                  fails only if the pull request changes its page

The facts are in facts/checks.yml, which explains each field. It fails (exit code 1),
saying what to do, if:
  - facts/checks.yml is malformed, or names a page or an Appendix B row that doesn't exist;
  - a sentence it names is no longer on its page (a sentence and its check change together);
  - a rule the book states as true today no longer holds on the chain.
A dated figure never fails. A node that does not answer is reported, never a failure.

Options for the daily run that publishes the site (.github/workflows/publish.yml):
  --report-only        never fail, only report
  --fallback           for a fact the node does not answer about, keep its result last published
                       on the site, with its date (only if the fact itself has not changed since)
  --open-issues        open an issue for each rule that no longer holds (needs the gh command)
"""
import argparse
import datetime
import json
import os
import re
import subprocess
import sys
import urllib.request

import yaml

from book import PAGES, ROOT, SITE_URL

CHECKS = ROOT / "facts" / "checks.yml"
APPENDIX_B = "appendix-b-key-numbers-with-dates"
READS = {"storage", "constant", "runtime_version", "subnets", "count", "values", "issued_per_block"}
NAMED = re.compile(r"^[A-Za-z]+\.[A-Za-z]+$")
# A change to these can change any check's result.
MACHINERY = {"facts/checks.yml", "scripts/chain.py", "scripts/check_chain.py", "requirements.txt"}
ISSUE_LABEL = "out-of-date"


def words(text: str) -> str:
    return " ".join(text.split())


def appendix_rows() -> set:
    page = next((page for page in PAGES if page.slug == APPENDIX_B), None)
    return {line.split("|")[1].strip() for line in (page.text if page else "").splitlines() if line.startswith("| ")}


def validate(checks) -> list:
    """Everything that can be checked without the chain."""
    if not isinstance(checks, list):
        return ["facts/checks.yml: must be a list of checks, each starting with '- id:'."]
    problems, seen = [], set()
    pages = {page.slug: words(page.text) for page in PAGES}
    rows = appendix_rows()
    for number, check in enumerate(checks, 1):
        name = f"facts/checks.yml, check {number}"
        if not isinstance(check, dict) or not check.get("id"):
            problems.append(f"{name}: no id.")
            continue
        name = f"facts/checks.yml, {check['id']}"
        if check["id"] in seen:
            problems.append(f"{name}: this id is used twice.")
        seen.add(check["id"])
        if check.get("kind") not in ("rule", "dated"):
            problems.append(f"{name}: kind must be rule or dated.")
        if not check.get("label"):
            problems.append(f"{name}: no label.")
        read = check.get("read")
        if not isinstance(read, dict) or len(read) != 1 or next(iter(read)) not in READS:
            problems.append(f"{name}: read must be one of {', '.join(sorted(READS))}.")
        else:
            how, what = next(iter(read.items()))
            target = what.get("map") if how == "count" and isinstance(what, dict) else what
            if how in ("storage", "constant", "values", "count") and not (isinstance(target, str) and NAMED.match(target)):
                problems.append(f"{name}: {how} must name Pallet.Item, as the chain spells it.")
            if how == "count" and not (isinstance(what, dict) and "equals" in what):
                problems.append(f"{name}: count needs map and equals.")
        if check.get("kind") == "rule":
            if "expect" not in check:
                problems.append(f"{name}: a rule needs expect, the value the book states.")
            if not check.get("book"):
                problems.append(f"{name}: a rule needs book, the sentences that state it.")
        for place in check.get("book") or []:
            page, text = (place or {}).get("page"), (place or {}).get("text", "")
            if page not in pages:
                problems.append(f"{name}: no page docs/{page}.md.")
            elif not text or words(text) not in pages[page]:
                problems.append(f'{name}: "{text}" is no longer in docs/{page}.md. If you changed that sentence, '
                                f"check the fact against the chain and update this check with it.")
        if check.get("appendix_b") and check["appendix_b"] not in rows:
            problems.append(f'{name}: Appendix B has no row named "{check["appendix_b"]}".')
        if check.get("kind") == "rule" and check.get("appendix_b") and \
                APPENDIX_B not in {(place or {}).get("page") for place in check.get("book") or []}:
            problems.append(f"{name}: a rule shown in Appendix B must also name the words of its row there, under book.")
    return problems


def read(chain, spec):
    how, what = next(iter(spec.items()))
    if how == "storage":
        return chain.storage(*what.split("."))
    if how == "constant":
        return chain.constant(*what.split("."))
    if how == "runtime_version":
        return chain.runtime
    if how == "subnets":
        return len([netuid for netuid in chain.netuids() if netuid != 0])
    if how == "count":
        return sum(1 for value in chain.per_subnet(*what["map"].split(".")).values() if value == what["equals"])
    if how == "values":
        return sorted(set(chain.per_subnet(*what.split(".")).values()))
    if how == "issued_per_block":
        return chain.issued_per_block()
    raise ValueError(how)


def holds(check, value) -> bool:
    expect = check["expect"]
    if isinstance(expect, (int, float)) and not isinstance(expect, bool) and isinstance(value, (int, float)):
        return abs(value - expect) <= float(check.get("within", 0)) + 1e-9 * max(1, abs(expect))
    return value == expect


def same_fact(result: dict, check: dict) -> bool:
    """An earlier result still answers this check: same fact, read the same way, same expected value."""
    return all(result.get(key) == check.get(key) for key in ("id", "kind", "read", "expect", "scale"))


def earlier(previous: dict | None, checks: list) -> dict:
    """The earlier results still valid for today's checks, each with the date it was read."""
    if not previous:
        return {}
    by_id = {check.get("id"): check for check in checks}
    return {result["id"]: {**result, "date": result.get("date", previous["date"])}
            for result in previous["checks"]
            if isinstance(result, dict) and result.get("id") in by_id and same_fact(result, by_id[result["id"]])
            and "shown" in result and not result.get("error")}


def describe(check: dict) -> dict:
    result = {key: check.get(key) for key in ("id", "kind", "label", "appendix_b", "read", "expect", "scale")}
    result["pages"] = sorted({place["page"] for place in check.get("book") or []})
    return result


def run(checks, previous: dict | None = None) -> dict:
    from chain import Chain, Missing  # needs requirements.txt; --offline does not

    chain = Chain()
    when = datetime.datetime.fromtimestamp(chain.timestamp / 1000, datetime.timezone.utc)
    date = f"{when.day} {when:%B %Y}"
    kept = earlier(previous, checks)
    results = []
    for check in checks:
        result = describe(check)
        result["date"] = date
        try:
            value = read(chain, check["read"])
            if check.get("scale") and isinstance(value, (int, float)) and not isinstance(value, bool):
                value = value / float(check["scale"])
            result["value"] = value
            result["shown"] = check.get("show", "{value}").format(value=value)
            result["holds"] = holds(check, value) if check["kind"] == "rule" else None
        except Missing as error:  # an upgrade removed or renamed it: the book's rule needs checking
            result.update(error=str(error), value=None, shown="no longer on the chain",
                          holds=False if check["kind"] == "rule" else None)
        except Exception as error:  # one unreadable fact does not stop the others
            if check["id"] in kept:
                result = kept[check["id"]]
            else:
                result.update(error=str(error), holds=None)
        results.append(result)
    return {
        "checked_at": when.isoformat(timespec="seconds"),
        "date": date,
        "block": chain.block,
        "runtime": chain.runtime,
        "node": chain.node,
        "checks": results,
    }


def changed_files(since: str) -> set:
    base = subprocess.run(["git", "merge-base", since, "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
    return set(subprocess.run(["git", "diff", "--name-only", base, "HEAD"], capture_output=True, text=True, check=True).stdout.split())


def report(status: dict, changed: set | None) -> list:
    """Prints every result; returns the rules that fail this run."""
    print(f"Chain read at block {status['block']:,} ({status['date']}, software version {status['runtime']}).")
    failing, lines = [], []
    for result in status["checks"]:
        if result.get("error") and result["holds"] is None:
            mark = "could not read"
        elif result.get("date") != status["date"]:
            mark = f"read {result['date']}"
        elif result["kind"] == "dated":
            mark = "today"
        else:
            mark = "holds" if result["holds"] else "NO LONGER HOLDS"
        print(f"  {mark:15} {result['label']}: {result.get('shown', result.get('error'))}")
        lines.append(f"| {result['label']} | {result.get('shown', result.get('error', ''))} | {mark} |")
        if result["kind"] == "rule" and result["holds"] is False:
            touched = changed is None or bool(changed & MACHINERY) or any(f"docs/{page}.md" in changed for page in result["pages"])
            pages = ", ".join(f"docs/{page}.md" for page in result["pages"])
            now = result["shown"] if result.get("value") is None else repr(result["value"])
            message = (f"{result['label']}: the book says {result['expect']!r}, the chain now says {now}. "
                       f"Update the sentences named for {result['id']} in facts/checks.yml ({pages}), then its expect.")
            if touched:
                failing.append(message)
            elif os.environ.get("GITHUB_ACTIONS"):
                print(f"::warning::{message} (Not caused by this pull request.)")
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as out:
            out.write(f"### The book's protocol facts, against the chain\n\nBlock {status['block']:,}, {status['date']}, "
                      f"software version {status['runtime']}.\n\n| Fact | On the chain | |\n|---|---|---|\n" + "\n".join(lines) + "\n")
    return failing


def open_issues(status: dict) -> None:
    """One open issue per rule that no longer holds; none is opened twice."""
    def gh(*arguments):
        return subprocess.run(["gh", *arguments], capture_output=True, text=True, check=True).stdout

    gh("label", "create", ISSUE_LABEL, "--color", "D93F0B", "--force",
       "--description", "A fact the book states no longer matches the chain")
    open_titles = {issue["title"] for issue in json.loads(gh("issue", "list", "--label", ISSUE_LABEL, "--state", "open",
                                                              "--limit", "200", "--json", "title"))}
    checks = {check["id"]: check for check in yaml.safe_load(CHECKS.read_text(encoding="utf-8"))}
    for result in status["checks"]:
        title = f"Out of date: {result['label']}"
        if result["kind"] != "rule" or result["holds"] is not False or title in open_titles:
            continue
        sentences = "\n".join(f'- docs/{place["page"]}.md: "{place["text"]}"' for place in checks[result["id"]].get("book", []))
        body = (f"The chain no longer matches what the book states.\n\n"
                f"**The book says:** {result['expect']!r}\n\n{sentences}\n\n"
                f"**The chain says:** {result['shown'] if result['value'] is None else repr(result['value']) + ' (' + result['shown'] + ')'}, at block {status['block']:,} on {status['date']}, "
                f"software version {status['runtime']}.\n\n"
                f"**To fix it:** check what changed (the release notes, the code, the announcements), correct the sentences "
                f"above with a source note, and update `{result['id']}` in facts/checks.yml (its `expect`, and its `text` if "
                f"you changed a sentence). `python scripts/check_chain.py` shows whether it holds again.\n\n"
                f"Opened by the daily check (.github/workflows/publish.yml).")
        gh("issue", "create", "--title", title, "--label", ISSUE_LABEL, "--body", body)
        print(f"Opened an issue: {title}")


def fallback() -> dict | None:
    """The results the site last published, at the address in mkdocs.yml."""
    url = SITE_URL.rstrip("/") + "/facts/status.json"
    try:
        request = urllib.request.Request(url, headers={"User-Agent": "bittensor-book-checks/1.0"})
        with urllib.request.urlopen(request, timeout=30) as response:
            status = json.load(response)
        return status if isinstance(status.get("checks"), list) and status.get("date") else None
    except Exception:
        return None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--status")
    parser.add_argument("--changed-since")
    parser.add_argument("--report-only", action="store_true")
    parser.add_argument("--fallback", action="store_true")
    parser.add_argument("--open-issues", action="store_true")
    options = parser.parse_args()

    try:
        checks = yaml.safe_load(CHECKS.read_text(encoding="utf-8"))
    except yaml.YAMLError as error:
        print(f"facts/checks.yml is not valid YAML: {error}")
        return 0 if options.report_only else 1
    problems = validate(checks)
    for problem in problems:
        print(f"  - {problem}")
    if not isinstance(checks, list):
        return 0 if options.report_only else 1
    if options.offline:
        rules = sum(1 for check in checks if check.get("kind") == "rule")
        print(f"{len(checks)} facts ({rules} rules) in facts/checks.yml; {len(problems)} problems.")
        return 1 if problems else 0
    if problems:
        checks = [check for check in checks if isinstance(check, dict) and check.get("id") and check.get("read")]

    previous = fallback() if options.fallback else None
    try:
        status = run(checks, previous)
    except Exception as error:
        warning = "::warning::" if os.environ.get("GITHUB_ACTIONS") else ""
        print(f"{warning}The node did not answer, so nothing was checked against the chain: {error}")
        kept = earlier(previous, checks)
        status = {**previous, "checks": [kept[check["id"]] for check in checks if check.get("id") in kept],
                  "kept_from_earlier": True} if kept else None
        if status:
            print(f"Kept {len(kept)} results saved on {previous['date']}.")
        if status and options.status:
            os.makedirs(os.path.dirname(options.status) or ".", exist_ok=True)
            with open(options.status, "w", encoding="utf-8") as out:
                json.dump(status, out, indent=1)
        return 0 if options.report_only else (1 if problems else 0)

    changed = changed_files(options.changed_since) if options.changed_since else None
    failing = report(status, changed)
    if options.status:
        os.makedirs(os.path.dirname(options.status) or ".", exist_ok=True)
        with open(options.status, "w", encoding="utf-8") as out:
            json.dump(status, out, indent=1)
    if options.open_issues:
        try:
            open_issues(status)
        except Exception as error:
            print(f"::warning::Could not open the issues: {error}")
    for message in failing:
        print(f"Out of date: {message}")
    if options.report_only:
        return 0
    return 1 if problems or failing else 0


if __name__ == "__main__":
    sys.exit(main())
