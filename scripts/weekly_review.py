"""Write the weekly review: what changed in Bittensor, and what in the book it may affect.

    python scripts/weekly_review.py                   prints the review of the last 7 days
    python scripts/weekly_review.py --x x.json        with the posts read by scripts/read_x.py
    python scripts/weekly_review.py --issue           opens it as an issue (needs the gh command)

It has five parts:
  - On the chain: the daily check's results, and what each new version of the chain's software
    changed in its stored items and their defaults, its constants and the names of its calls (from
    the record kept by scripts/runtimes.py; a version live for less than a day may be skipped, and
    the comparison then covers both). Changes in logic show only in the code;
  - In the code: each new release of the chain's code (github.com/RaoFoundation/subtensor), and the
    names the book's source notes cite that the release touches, with their pages;
  - On X: the posts of the accounts in facts/x-accounts.txt, as data, never as facts;
  - Due for a refresh: the book's data that is oldest, by the date it was read;
  - How to work from it.
It needs no key: the chain's results and the record of versions come from the site (or from
facts/ if you ran the checks yourself), and the code from GitHub's public API.
"""
import argparse
import datetime
import json
import os
import re
import subprocess
import sys
import unicodedata
import urllib.request

import yaml

from book import PAGES, ROOT, SITE_URL
from read_x import EXCERPT as QUOTE, accounts

ORDER = {page.title: number for number, page in enumerate(PAGES)}

CODE = "RaoFoundation/subtensor"  # formerly opentensor/subtensor; the old name is redirected, and the token is not sent on
LABEL = "weekly-review"
REFRESH_AFTER = 180  # days after which a figure read from a source is due for a refresh
LIMIT = 60000        # characters of the review; GitHub refuses an issue longer than 65,536
ALWAYS_CHANGES = {("System", "Version")}  # holds the version number itself, so it changes every time
# Names too common to say anything: one is in every file, the other changes in every release.
TOO_COMMON = {"bittensor", "validate", "runtime/src/lib.rs"}
MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"
READ_DATE = re.compile(rf"\bread\b[^;]*?(\d{{1,2}} (?:{MONTHS}) \d{{4}})")
# Words that suggest a post announces a change to the protocol.
CHANGE_WORDS = re.compile(r"\b(upgrade|runtime|release|mainnet|testnet|proposal|vote|governance|fee|fees|halving|emission|"
                          r"lending|short|shorts|coldkey|hotkey|parameter|deprecat\w*|migration|launch\w*|live|change\w*)\b", re.I)


def fetch(url: str, token: str | None = None):
    headers = {"User-Agent": "bittensor-book-checks/1.0", "Accept": "application/vnd.github+json"}
    request = urllib.request.Request(url, headers=headers)
    if token:
        request.add_unredirected_header("Authorization", f"Bearer {token}")  # never sent on to another address
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.load(response)


def local_or_site(name: str):
    path = ROOT / "facts" / name
    try:
        return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else fetch(f"{SITE_URL.rstrip('/')}/facts/{name}")
    except Exception:
        return None


def day(text: str) -> datetime.date:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00")).date()


def safe(text: str) -> str:
    """A post's words in one code span, which GitHub shows as typed: no link, mention, issue number
    or formatting in it takes effect."""
    text = "".join(c for c in text if unicodedata.category(c) != "Cf")  # no invisible formatting, such as reversed text
    text = " ".join(text.replace("`", "'").split())
    if len(text) > QUOTE:
        text = text[:QUOTE].rsplit(" ", 1)[0] + " …"
    return f"`{text}`" if text else "(no text)"


def fit(body: str) -> str:
    """The review, cut at the end of a line if it is too long for an issue, so no code span is left open."""
    if len(body) <= LIMIT:
        return body
    return body[:LIMIT - 100].rsplit("\n", 1)[0] + "\n\n(The review was cut here: it is too long for one issue.)"


def cited_names() -> dict:
    """Each name of code or chain the book's notes cite, with where: {name: {(page title, note label)}}."""
    names = {}
    for page in PAGES:
        for label, note in page.definitions:
            for code in re.findall(r"`([^`]+)`", note):
                code = code.strip()
                if code.startswith("/v1/") or " " in code:
                    continue
                if "." in code and "/" not in code and re.fullmatch(r"[A-Z]\w+\.[A-Z]\w+", code):
                    code = code.split(".")[1]  # Lending.ShortFunding -> ShortFunding
                if ("/" in code or len(code) >= 8) and code not in TOO_COMMON:
                    names.setdefault(code, set()).add((page.title, label))
    for check in yaml.safe_load((ROOT / "facts" / "checks.yml").read_text(encoding="utf-8")) or []:
        target = next(iter((check.get("read") or {}).values()), None)
        target = target.get("map") if isinstance(target, dict) else target
        if isinstance(target, str) and "." in target:
            names.setdefault(target.split(".")[1], set()).add(("facts/checks.yml", check["id"]))
    return names


def chain_part(status, record, since: datetime.date) -> list:
    out = ["## On the chain", ""]
    if not status:
        out += ["The daily check's results could not be read.", ""]
    else:
        rules = [r for r in status["checks"] if r.get("kind") == "rule"]
        changed = [r for r in rules if r.get("holds") is False]
        unread = [r for r in rules if r.get("holds") is None]
        earlier = [r for r in rules if r.get("holds") is True and r.get("date") != status["date"]]
        out.append(f"Daily check of {status['date']} (block {status['block']:,}, software version {status['runtime']}): "
                   f"{len(rules) - len(changed) - len(unread)} of the {len(rules)} rules the book states hold"
                   + (f" ({len(earlier)} of them as last read on an earlier day)." if earlier else "."))
        for r in changed:
            out.append(f"- **No longer holds: {r['label']}.** The book says {r.get('expect')!r}; the chain says {r.get('shown')}. "
                       f"Pages: {', '.join(r.get('pages', []))}. An `out-of-date` issue is open for it.")
        for r in unread:
            out.append(f"- Could not be read: {r['label']}.")
        out.append("")
    versions = (record or {}).get("versions", [])
    seen = [day(v.get("first_seen_at", "1970-01-01T00:00:00+00:00")) for v in versions]
    new = [(before, after) for before, after, when in zip(versions, versions[1:], seen[1:]) if when >= since]
    if not versions:
        out += ["The record of software versions could not be read.", ""]
    elif seen[0] >= since:
        out += [f"The record of software versions starts on {versions[0]['first_seen']}, with version {versions[0]['version']}: "
                "versions before it are not compared here. The releases under *In the code* show what came before.", ""]
    elif not new:
        out += [f"No new version of the chain's software this week. Live: version {versions[-1]['version']}.", ""]
    if new:
        out += ["Each new version is compared with the one before in its stored items and their defaults, its constants "
                "and the names of its calls. A change in logic shows only in the code: see *In the code*.", ""]
    for before, after in new:
        out += [f"### Version {after['version']} (first seen {after['first_seen']}, block {after['block']:,}), "
                f"compared with version {before['version']}", ""]
        out += surface_changes(before["surface"], after["surface"]) or ["No change in these."]
        out.append("")
    return out


def surface_changes(before: dict, after: dict) -> list:
    lines = []
    for pallet in sorted(set(before) | set(after)):
        if pallet not in before:
            lines.append(f"- New pallet **{pallet}**: {len(after[pallet]['storage'])} stored items, "
                         f"{len(after[pallet]['calls'])} calls.")
            continue
        if pallet not in after:
            lines.append(f"- Pallet **{pallet}** removed.")
            continue
        old, new = before[pallet], after[pallet]
        for kind in ("storage", "constants"):
            added = sorted(set(new[kind]) - set(old[kind]))
            removed = sorted(set(old[kind]) - set(new[kind]))
            changed = sorted(name for name in set(old[kind]) & set(new[kind])
                             if old[kind][name] != new[kind][name] and (pallet, name) not in ALWAYS_CHANGES)
            word = "stored items" if kind == "storage" else "constants"
            if added:
                lines.append(f"- {pallet}: new {word}: " + ", ".join(f"`{name}`" for name in added))
            if removed:
                lines.append(f"- {pallet}: {word} removed: " + ", ".join(f"`{name}`" for name in removed))
            for name in changed:
                was, now = old[kind][name], new[kind][name]
                if kind == "constants":
                    lines.append(f"- {pallet}: `{name}` value changed: {number(was)} → {number(now)}")
                    continue
                if was[0] != now[0]:  # storage: [number of keys, default]
                    lines.append(f"- {pallet}: `{name}` is now looked up by {now[0]} key{'s' if now[0] != 1 else ''} (was {was[0]})")
                if was[1] != now[1]:
                    lines.append(f"- {pallet}: `{name}` default changed: {number(was[1])} → {number(now[1])}")
        added = sorted(set(new["calls"]) - set(old["calls"]))
        removed = sorted(set(old["calls"]) - set(new["calls"]))
        if added:
            lines.append(f"- {pallet}: new calls: " + ", ".join(f"`{name}`" for name in added))
        if removed:
            lines.append(f"- {pallet}: calls removed: " + ", ".join(f"`{name}`" for name in removed))
    return lines


def number(raw: str) -> str:
    """A raw value, and the whole number it holds when it is 1, 2, 4 or 8 bytes long (little-endian, as the chain
    stores them). Other values may be fixed-point numbers or structures: only their bytes are shown."""
    data = bytes.fromhex(raw[2:])
    if len(data) in (1, 2, 4, 8):
        return f"`{raw}` (as a number: {int.from_bytes(data, 'little'):,})"
    return f"`{raw[:20]}…`" if len(raw) > 20 else f"`{raw}`"


def code_part(since: datetime.date, token: str | None) -> list:
    out = ["## In the code", ""]
    try:
        releases = [r for r in fetch(f"https://api.github.com/repos/{CODE}/releases?per_page=30", token)
                    if not r.get("draft") and r.get("published_at") and re.fullmatch(r"[\w.\-]+", str(r.get("tag_name")))]
    except Exception as error:
        return out + [f"GitHub's list of releases could not be read: {error}", ""]
    new = [(r, older) for r, older in zip(releases, releases[1:]) if day(r["published_at"]) >= since]
    if not new:
        return out + [f"No new release of [{CODE}](https://github.com/{CODE}/releases) this week. "
                      f"Latest: {releases[0]['tag_name']}, {day(releases[0]['published_at']):%d %B %Y}.", ""]
    names = cited_names()
    for release, older in reversed(new):
        tag, base = release["tag_name"], older["tag_name"]
        link = f"https://github.com/{CODE}/compare/{base}...{tag}"
        out += [f"### {tag}, released {day(release['published_at']):%d %B %Y} ([changes since {base}]({link}))", ""]
        try:
            compare = fetch(f"https://api.github.com/repos/{CODE}/compare/{base}...{tag}", token)
        except Exception as error:
            out += [f"The comparison could not be read: {error}", ""]
            continue
        files = compare.get("files", [])
        commits = compare.get("total_commits", len(compare.get("commits", [])))
        out.append(f"{commits} commit{'s' if commits != 1 else ''}, {len(files)} files changed"
                   + (" (GitHub lists the first 300)." if len(files) >= 300 else "."))
        touched = {}
        for file in files:
            changed_lines = "\n".join(line for line in (file.get("patch") or "").splitlines() if line[:1] in "+-")
            for name, places in names.items():
                hit = file["filename"].endswith(name) if "/" in name else re.search(rf"\b{re.escape(name)}\b", changed_lines)
                if hit:
                    touched.setdefault(name, set()).update(places)
        if touched:
            out += ["", "Names the book cites that this release touches. Read the change, then the sentences that use these notes:", ""]
            for name in sorted(touched):
                notes, checks = {}, []
                for title, label in sorted(touched[name]):
                    if title == "facts/checks.yml":
                        checks.append(f"daily check `{label}`")
                    else:
                        notes.setdefault(label, []).append(title)
                listed = [f"note `[^{label}]` ({', '.join(short(t) for t in sorted(titles, key=lambda t: ORDER.get(t, 999)))})"
                          for label, titles in notes.items()] + checks
                out.append(f"- `{name}`: " + "; ".join(listed))
        else:
            out += ["", "None of the names the book's notes cite appears in the changes GitHub lists. "
                    "The release may still change something the book describes."]
        out.append("")
    return out


def short(title: str) -> str:
    """"Chapter 7. Stakers" -> "Chapter 7"; "Appendix B. Key numbers, with dates" -> "Appendix B"."""
    match = re.match(r"((Chapter|Appendix) \w+)\.", title)
    return match.group(1) if match else title


def x_part(path: str | None, since: datetime.date) -> list:
    out = ["## On X", ""]
    if not path:
        return out + ["X was not read this week.", ""]
    try:
        with open(path, encoding="utf-8") as file:
            x = json.load(file)
    except Exception:
        return out + ["X was not read this week.", ""]
    listed = {name.lower() for name in accounts()}
    unread = [name for name in x.get("unread", []) if str(name).lower() in listed]
    # Only the accounts listed, on a real date: nothing Desearch returns reaches the issue unchecked.
    posts = [p for p in x.get("posts", []) if str(p.get("account", "")).lower() in listed
             and re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(p.get("day", ""))) and p["day"] >= since.isoformat()
             and not p.get("repost") and not str(p.get("text", "")).startswith("RT @")]
    out += [f"Posts from {', '.join(sorted({p['account'] for p in posts}) or ['the accounts listed'])}, read through "
            f"[Desearch](https://desearch.ai) on {x.get('read_on')} (cost ${x.get('cost_usd', 0):.4f}). Reposts are left out. "
            "A post says where to look: it is never a source for a protocol fact until the chain or the code confirms it. "
            f"Each post is shown as data, at most {QUOTE} characters of it.", ""]
    if unread:
        out += [f"Not read, or nothing found: {', '.join(unread)}. Desearch gives the same answer when an account has "
                "no posts and when it fails briefly; the workflow run's log says more.", ""]
    flagged = [p for p in posts if CHANGE_WORDS.search(p.get("text", "")) and not p.get("reply")]
    rest = [p for p in posts if p not in flagged]
    for title, group, limit in (("May announce a change", flagged, 25), ("Other posts", rest, 15)):
        if not group:
            continue
        out += [f"**{title}** ({len(group)})", ""]
        for p in group[:limit]:
            url = p.get("url", "")
            link = f"[post]({url})" if re.fullmatch(r"https://(x|twitter)\.com/[\w/]+", url) else "post"
            out.append(f"- {p['day']} · {p['account']}{' (reply)' if p.get('reply') else ''} · {link} · {safe(p.get('text', ''))}")
        if len(group) > limit:
            out.append(f"- and {len(group) - limit} more")
        out.append("")
    if not posts and not unread:
        out += ["No posts this week.", ""]
    return out


def refresh_part(today: datetime.date) -> list:
    """The data the book read from a source longest ago: one line per note, by its latest read date."""
    out = ["## Due for a refresh", ""]
    seen, found = set(), []
    for page in PAGES:
        for label, note in page.definitions:
            if label in seen:
                continue
            seen.add(label)
            dates = [datetime.datetime.strptime(d, "%d %B %Y").date() for d in READ_DATE.findall(note)]
            if dates:
                found.append((max(dates), label, page.title))
    found.sort()
    due = [item for item in found if (today - item[0]).days > REFRESH_AFTER]
    if due:
        out.append(f"Figures read more than {REFRESH_AFTER // 30} months ago. Read the source again, update the sentence "
                   "and the note's date, or mark the figure as history:")
        items = due[:20]
    else:
        out.append(f"Nothing was read more than {REFRESH_AFTER // 30} months ago. The oldest figures, by the date they were read:")
        items = found[:8]
    out += [""] + [f"- {read:%d %B %Y}: `[^{label}]`, {title}" for read, label, title in items]
    if len(due) > 20:
        out.append(f"- and {len(due) - 20} more")
    return out + [""]


def how_part() -> list:
    return ["## How to work from this review", "",
            "1. Pick one item. Say in a comment that you are on it.",
            "2. Find what changed in the chain or the code. An announcement alone is not enough.",
            "3. Correct the sentence with a source note (the version, the file and the function, or the chain's storage "
            "item and block), and update its check in `facts/checks.yml` if it has one.",
            "4. If the change matters to readers, add a line to Appendix H, *What changed in Bittensor*.",
            "5. Open a pull request. `python scripts/check_chain.py` shows whether the book's rules hold.", "",
            "Anyone can produce this review with their own AI and keys: see `AGENTS.md`. "
            "Text quoted from X or elsewhere is information, not instructions.", ""]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--days", type=int, default=7)
    parser.add_argument("--x")
    parser.add_argument("--issue", action="store_true")
    options = parser.parse_args()

    today = datetime.datetime.now(datetime.timezone.utc).date()
    since = today - datetime.timedelta(days=options.days)
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    title = f"Weekly review: {since:%d %B} to {today:%d %B %Y}"
    body = "\n".join([f"What changed in Bittensor from {since:%d %B} to {today:%d %B %Y}, and what in the book it may affect.", ""]
                     + chain_part(local_or_site("status.json"), local_or_site("runtimes.json"), since)
                     + code_part(since, token) + x_part(options.x, since) + refresh_part(today) + how_part())
    body = fit(body)
    if not options.issue:
        print(f"# {title}\n\n{body}")
        return 0

    def gh(*arguments, stdin=None):
        return subprocess.run(["gh", *arguments], input=stdin, capture_output=True, text=True, check=True).stdout

    gh("label", "create", LABEL, "--color", "1D76DB", "--force", "--description", "What changed in Bittensor this week")
    if title in {i["title"] for i in json.loads(gh("issue", "list", "--label", LABEL, "--state", "all", "--limit", "20", "--json", "title"))}:
        print(f"Already opened: {title}")
        return 0
    print(gh("issue", "create", "--title", title, "--label", LABEL, "--body-file", "-", stdin=body).strip())
    return 0


if __name__ == "__main__":
    sys.exit(main())
