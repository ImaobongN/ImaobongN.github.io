"""Pull H-1B / travel-ban / consulate news for Nigerians from RSS feeds into data/feed.json.
Standard library only. Runs in GitHub Actions; no AI step."""
import json, re, sys, html, os
import urllib.request, urllib.parse
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from datetime import datetime, timezone

OUT = os.environ.get("FEED_OUT", "feed.json")
MIN_DATE = "2025-12-01"
KEEP = 300

def gnews(q):
    return "https://news.google.com/rss/search?" + urllib.parse.urlencode(
        {"q": q + " when:30d", "hl": "en-US", "gl": "US", "ceid": "US:en"})

FEEDS = [
    gnews('H-1B Nigeria OR Nigerian'),
    gnews('"travel ban" Nigeria visa'),
    gnews('"Proclamation 10998" OR "39 countries" travel ban'),
    gnews('US embassy Abuja OR "Lagos consulate" visa'),
    gnews('H-1B fee OR rule OR lottery USCIS'),
    gnews('site:fragomen.com United States'),
    gnews('site:travel.state.gov OR site:uscis.gov H-1B OR "travel ban"'),
]

# Must mention at least one of these to be kept.
RELEVANT = re.compile(r"h-?1b|travel ban|proclamation|visa|uscis|consulate|embassy|immigra", re.I)
# ...and must be about the United States.
US = re.compile(r"h-?1b|uscis|\bu\.?s\.?\b|\busa\b|united states|america|state department|white house|trump|"
                r"proclamation|travel ban|dhs|homeland security|green card|\bperm\b|\bopt\b", re.I)
OTHER = re.compile(r"\b(uk|britain|canada|china|turkey|ireland|saudi|schengen|germany|german|korea|dubai|uae|"
                   r"australia|france|italy|spain|netherlands|qatar|japan|india's)\b", re.I)
def relevant(title):
    return bool(RELEVANT.search(title) and US.search(title) and not (OTHER.search(title) and not re.search(r"h-?1b|\bu\.?s\.?\b|united states", title, re.I)))
TOPIC = [
    ("con", re.compile(r"abuja|lagos|consulate|embassy|appointment|interview|wait time", re.I)),
    ("ban", re.compile(r"travel ban|proclamation|39 countries|restricted countr|entry ban", re.I)),
    ("h1b", re.compile(r"h-?1b|uscis|work visa|skilled worker|lottery|prevailing wage|perm", re.I)),
]
PRIORITY = re.compile(
    r"nigeria.*(ban|suspend|restrict|lift|remov)|(ban|suspend|restrict|lift|remov).*nigeria|"
    r"travel ban (expand|lift|end|revis|review)|proclamation|abuja.*(resum|reopen|suspend)|"
    r"h-?1b.*(\$1\d\d,|\$100,000|fee).*(final|court|block|vacat|struck)|uscis.*(hold|pause)",
    re.I)

def text(el, tag):
    x = el.find(tag)
    return (x.text or "").strip() if x is not None and x.text else ""

def clean(s):
    s = re.sub(r"<[^>]+>", " ", html.unescape(s or ""))
    return re.sub(r"\s+", " ", s).strip()

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (news-tracker)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()

def parse(xml_bytes):
    out = []
    root = ET.fromstring(xml_bytes)
    for it in root.iter("item"):
        title = clean(text(it, "title"))
        link = text(it, "link")
        if not title or not re.match(r"^https?://", link):
            continue
        src_el = it.find("source")
        source = clean(src_el.text) if src_el is not None and src_el.text else urllib.parse.urlparse(link).netloc
        # Google News titles end with " - Source"; drop that suffix.
        if source and title.endswith(" - " + source):
            title = title[: -len(source) - 3]
        try:
            d = parsedate_to_datetime(text(it, "pubDate")).astimezone(timezone.utc).date().isoformat()
        except Exception:
            continue
        if d < MIN_DATE or not relevant(title):
            continue
        summary = clean(text(it, "description"))
        if summary.startswith(title[:40]) or len(summary) < 40:
            summary = ""
        topic = next((k for k, rx in TOPIC if rx.search(title)), "h1b")
        prio = 1 if PRIORITY.search(title) else 0
        out.append({"date": d, "topic": topic, "title": title[:220], "summary": summary[:300],
                    "source": source[:80], "url": link, "priority": prio})
    return out

def norm(t):
    return re.sub(r"[^a-z0-9 ]", "", t.lower())[:80]

def main():
    old = []
    if os.path.exists(OUT):
        try:
            old = json.load(open(OUT)).get("items", [])
            before = len(old)
            old = [i for i in old if relevant(i.get("title", ""))]
            pruned = before - len(old)
        except Exception:
            old = []
    seen = {norm(i["title"]) for i in old}
    new = []
    for f in FEEDS:
        try:
            for item in parse(fetch(f)):
                k = norm(item["title"])
                if k not in seen:
                    seen.add(k)
                    new.append(item)
        except Exception as e:
            print("feed failed:", f, e, file=sys.stderr)
    if not new and not locals().get("pruned") and os.path.exists(OUT):
        print("0 new; leaving feed unchanged")
        return
    items = sorted(old + new, key=lambda i: i["date"], reverse=True)[:KEEP]
    data = {"updated": datetime.now(timezone.utc).isoformat(timespec="minutes"), "items": items}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as fh:
        json.dump(data, fh, indent=1, ensure_ascii=False)
    print(f"{len(new)} new, {len(items)} total")

if __name__ == "__main__":
    if len(sys.argv) > 1:  # test mode: parse a local RSS file
        print(json.dumps(parse(open(sys.argv[1], "rb").read()), indent=1))
    else:
        main()
