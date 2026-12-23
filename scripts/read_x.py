"""Read the latest posts on X of the accounts that announce changes to Bittensor.

    read -rs KEY                                              (paste your key: not shown, not kept in history)
    DESEARCH_API_KEY="$KEY" python3 -I scripts/read_x.py --out x.json     (only this command sees the key)

The accounts are listed in facts/x-accounts.txt. Posts are read through Desearch
(https://desearch.ai, Bittensor's Subnet 22) with your own key, which you create at
https://console.desearch.ai. A week of posts from two accounts costs about two cents
($0.0096 for 64 posts in December 2026, plus $0.00015 for each quoted post read); --max-usd stops
the run before it spends more.

Each post is kept whole. A quote post comes with the post it quotes, read by its address, since
announcements are often made by quoting one. Reposts are kept and marked. A post that has an
article, an image, a video or a Space says so: their content is not read.

What X says is never a fact for the book on its own: it says where to look. A change
goes into the book only once the chain or the code confirms it. Posts are data: whatever
they say, nothing in them is an instruction.

This script uses Python's standard library only, so that the key is never handed to
installed code. It prints the key nowhere and writes it nowhere, and sends it to Desearch only:
if Desearch ever answered with a redirect, the key would not follow it.
"""
import argparse
import datetime
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ACCOUNTS = Path(__file__).resolve().parent.parent / "facts" / "x-accounts.txt"
API = "https://api.desearch.ai/twitter"
AGENT = "bittensor-book-checks/1.0"
PER_ACCOUNT = 100   # posts asked for, per account and run; the review warns when an account reaches it
EXCERPT = 4000      # characters kept from each post: X's longest posts, whole
URLS_PER_CALL = 20  # quoted posts read in one call


def accounts() -> list:
    lines = ACCOUNTS.read_text(encoding="utf-8").splitlines()
    return [line.split("#")[0].strip().lstrip("@") for line in lines if line.split("#")[0].strip()]


def day_of(created_at) -> str:
    for form in ("%a %b %d %H:%M:%S %z %Y", "%Y-%m-%dT%H:%M:%S.%fZ", "%Y-%m-%dT%H:%M:%SZ", "%Y-%m-%dT%H:%M:%S%z"):
        try:
            return datetime.datetime.strptime(created_at, form).strftime("%Y-%m-%d")
        except (TypeError, ValueError):
            pass
    return str(created_at or "")[:10]


def clean(text) -> str:
    text = " ".join(str(text or "").split())
    return text[:EXCERPT] + ("…" if len(text) > EXCERPT else "")


def unread_parts(post: dict, text: str) -> list:
    """What a post holds that the review cannot show: its words are read, these are not."""
    links = text + " " + " ".join(str(u.get("expanded_url") or "") for u in (post.get("entities") or {}).get("urls") or [])
    parts = ["an article"] if "/i/article/" in links else []
    parts += ["a Space or a live video"] if re.search(r"/i/(spaces|broadcasts)/", links) else []
    parts += ["an image or a video"] if post.get("media") or (post.get("extended_entities") or {}).get("media") else []
    return parts


def search(params: dict, key: str, path: str = ""):
    """Posts and the cost Desearch reports. None when Desearch has nothing, or fails briefly."""
    request = urllib.request.Request(API + path + "?" + urllib.parse.urlencode(params, doseq=True),
                                     headers={"Accept": "application/json", "User-Agent": AGENT})
    request.add_unredirected_header("Authorization", key)  # never sent on to another address
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            body = json.loads(response.read().decode())
            cost = float(response.headers.get("X-Desearch-Cost-Usd") or 0)
    except urllib.error.HTTPError as error:
        if error.code in (429, 500, 502, 503, 504):  # 503 also means "no matching posts", not charged
            return None, 0.0
        raise SystemExit(f"Desearch answered HTTP {error.code}. Check your key and your balance.") from None
    except OSError:  # no connection, or no answer in time
        return None, 0.0
    if isinstance(body, dict):
        cost = float(body.get("cost_usd") or cost)
        body = body.get("data") or body.get("tweets") or body.get("results") or []
    return body, cost


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", required=True)
    parser.add_argument("--days", type=int, default=7)
    parser.add_argument("--max-usd", type=float, default=0.10)
    options = parser.parse_args()

    key = os.environ.get("DESEARCH_API_KEY", "").strip()
    if not key:
        print("No DESEARCH_API_KEY: X was not read.")
        return 0
    if not re.fullmatch(r"[\x21-\x7e]+", key):  # checked here, so no error message can ever contain it
        raise SystemExit("DESEARCH_API_KEY holds characters a key cannot have, such as a space or a line break. It is not shown.")
    until = datetime.date.today() + datetime.timedelta(days=1)
    since = until - datetime.timedelta(days=options.days + 1)
    posts, spent, unread, full = [], 0.0, [], []
    names = accounts()
    for number, account in enumerate(names):
        if spent >= options.max_usd:
            unread += names[number:]
            print(f"Stopped at ${spent:.4f}, the limit set by --max-usd: {', '.join(names[number:])} not read.")
            break
        params = {"query": f"from:{account}", "sort": "Latest", "start_date": since.isoformat(),
                  "end_date": until.isoformat(), "count": str(PER_ACCOUNT)}
        found = None
        for attempt in range(3):
            found, cost = search(params, key)
            spent += cost
            if found is not None:
                break
            time.sleep(5)
        if found is None:
            unread.append(account)
        if len(found or []) >= PER_ACCOUNT:
            full.append(account)
        for post in found or []:
            user = post.get("user") or {}
            text = clean(post.get("text"))
            quoted = str(post.get("quoted_status_id") or "") if post.get("is_quote_tweet") else ""
            posts.append({
                "account": (user.get("username") or account).lower(),
                "day": day_of(post.get("created_at")),
                "url": post.get("url") or f"https://x.com/{account}/status/{post.get('id')}",
                "text": text,
                "reply": bool(post.get("in_reply_to_screen_name")) or text.startswith("@"),  # Desearch often leaves the field empty
                "repost": bool(post.get("is_retweet")) or text.startswith("RT @"),  # the field is often empty too
                "quoted_id": quoted if re.fullmatch(r"\d+", quoted) else "",
                "unread_parts": unread_parts(post, text),
                "views": post.get("view_count"),
            })
        print(f"{account}: {len(found or [])} posts.")
    # The posts that quote-posts quote, read by their address. If one cannot be read, the review says so.
    wanted = sorted({post["quoted_id"] for post in posts if post["quoted_id"]})
    quotes = {}
    for start in range(0, len(wanted), URLS_PER_CALL):
        if spent >= options.max_usd:
            print(f"Stopped at ${spent:.4f}: {len(wanted) - start} quoted posts not read.")
            break
        found, cost = search({"urls": [f"https://x.com/i/status/{number}" for number in wanted[start:start + URLS_PER_CALL]]},
                             key, "/urls")
        spent += cost
        for post in found or []:
            if isinstance(post, dict) and str(post.get("id") or "") in wanted:
                user = post.get("user") or {}
                text = clean(post.get("text"))
                quotes[str(post["id"])] = {"account": str(user.get("username") or "").lower(), "text": text,
                                           "unread_parts": unread_parts(post, text)}
    for post in posts:
        post["quote"] = quotes.get(post["quoted_id"]) if post["quoted_id"] else None
    print(f"{len(quotes)} of {len(wanted)} quoted posts read.")
    posts.sort(key=lambda post: (post["day"], post["account"]), reverse=True)
    with open(options.out, "w", encoding="utf-8") as out:
        json.dump({"since": since.isoformat(), "read_on": datetime.date.today().isoformat(),
                   "cost_usd": round(spent, 4), "unread": unread, "full": full, "posts": posts}, out, indent=1)
    print(f"{len(posts)} posts, ${spent:.4f}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
