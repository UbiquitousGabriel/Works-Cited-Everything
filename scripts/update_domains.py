"""Adds fresh domain names to data/domains.csv. Runs daily from GitHub Actions.

1. Downloads today's Tranco list (a public ranking of about a million domains).
2. Drops anything on public adult, gambling, malware and phishing blocklists, or matching BAD_WORDS.
3. Appends a random batch of names we don't have yet, and removes any that have since been blocklisted.

Usage: python scripts/update_domains.py [how_many_to_add]
"""
import io, random, re, sys, urllib.request, zipfile
from pathlib import Path

ADD = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
CAP = 400_000  # keeps the file small enough to load on a phone
FILE = Path(__file__).resolve().parent.parent / "data" / "domains.csv"
TRANCO = "https://tranco-list.eu/top-1m.csv.zip"
RAW = "https://raw.githubusercontent.com/"
BLOCKLISTS = [
    RAW + "StevenBlack/hosts/master/alternates/fakenews-gambling-porn/hosts",
    RAW + "blocklistproject/Lists/master/porn.txt",
    RAW + "blocklistproject/Lists/master/gambling.txt",
    RAW + "blocklistproject/Lists/master/malware.txt",
    RAW + "blocklistproject/Lists/master/phishing.txt",
]
BAD_WORDS = re.compile(
    r"porn|perv|gaym|sex|xxx|xvid|xham|xnxx|adult|fuck|cock|dick|tits|boob|milf|teen|nude|naked|escort|hentai|erot"
    r"|cams?\b|camgirl|livejasmin|chatur|fetish|bdsm|slut|whore|bitch|pussy|anal(?!y|o)|cum(?!b|m|u|e)|orgas"
    r"|playboy|hooker|swinger|incest|loli|rape|nazi|nigg|jizz|tube8|redtube|youjiz|spank|brazz|bang|viagra|cialis"
    r"|casino|poker|slots?|bet\d|\dbet|bet\.|togel|judi|gacor|jackpot|torrent|warez|crack|keygen|pirate|malware|phish"
    r"|doubleclick|adserv|track(er|ing)|redirect|popunder|popads|popcash|adsrv|^ads?\d*\.|girls|babes|dating|jav"
    r"|vegas\d|\d{2,}jaya|jaya\d|toto\d|\d{2,}(?:win|slot|toto)"
    r"|18\+?|amateur|voyeur|webcam|shemale|tranny|ass(es)?\.|bigass|suck|horny|kink|stripper|vagina|penis|upskirt|download",
    re.I)
BAD_TLDS = set("xxx porn sex adult top click loan win bid download stream gdn men review party trade date racing "
               "cam tk ml ga cf gq xyz pw webcam casino bet onion icu cyou sbs cfd bond vip arpa".split())
SHAPE = re.compile(r"(?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+[a-z]{2,}")


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "works-cited-everything"})
    with urllib.request.urlopen(req, timeout=180) as r:
        return r.read()


blocked = set()
for url in BLOCKLISTS:
    for line in get(url).decode("utf-8", "ignore").splitlines():
        parts = line.split("#")[0].split()
        if parts:
            blocked.add(parts[-1].lower().removeprefix("www."))
if len(blocked) < 100_000:
    sys.exit("The blocklists look too short, so nothing was changed.")


def ok(d):
    if len(d) > 38 or "xn--" in d or not SHAPE.fullmatch(d):
        return False
    parts = d.split(".")
    if parts[-1] in BAD_TLDS or sum(c.isdigit() for c in d) > 4:
        return False
    if any(".".join(parts[i:]) in blocked for i in range(len(parts) - 1)):
        return False
    return not BAD_WORDS.search(d)


have = [d for d in FILE.read_text().split()[1:] if ok(d)]
known = set(have)
with zipfile.ZipFile(io.BytesIO(get(TRANCO))) as z:
    ranked = z.read(z.namelist()[0]).decode().split()
fresh = [d for d in (row.split(",")[1].lower() for row in ranked) if d not in known and ok(d)]
new = random.sample(fresh, min(ADD, len(fresh), max(0, CAP - len(have))))
FILE.write_text("domain\n" + "\n".join(have + new) + "\n")
print(f"{len(have):,} kept, {len(new):,} added, {len(have) + len(new):,} total")
