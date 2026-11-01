"""Build tungsten.bet from data/ and build/.

    python3 -I build/assemble.py          # writes every page in deploy/
    python3 -I build/assemble.py --check  # exit 1 if the deployed pages differ from what the data builds

The data is the source of truth:
    data/items.json   the 23 AI results on the James page (edit these, then rebuild)
    data/ladder.json  the author's four ladder ratings per item
    data/bets.json    Eric's tungsten bets: the cubes he has announced winning, and the open ones
    data/cubes.json   one page per won cube: the terms and the thread
    data/open.json    one page per open bet that is a thread, not a dataset: terms, thread, anything written beside it
    data/incoming.json  one page per bet that is settled while its cube has not arrived (tungsten.bet/ziggamon):
                      terms and the story, in the page's own words
    data/posts.json   the text of every post those pages quote, as fetched from x.com
    data/hexicans.json  the money bets with HEX and PulseChain holders (tungsten.bet/hexicans)
    data/pls_daily.json PLS daily prices from PulseX, launch to the last deadline
The templates hold everything else:
    build/template.html   the James page; /*ITEMS*/ and /*LADDER*/ are replaced by the data blocks
    build/root.html       the front page; /*STYLE*/ takes the James page's stylesheet so the two stay
                          in one visual system, /*SHELF*/ the pyramid of cubes, /*TROPHIES*/ the cubes won,
                          /*INCOMING*/ the cubes owed but not here yet, /*OPEN*/ the open bets, one box each,
                          /*RECORD*/ the tally
    build/cube.html       one cube page (tungsten.bet/adam and the others), filled from cubes.json and posts.json;
                          an incoming cube's page uses it too, with its story where the thread would be
    build/bet.html        one open-bet page (tungsten.bet/secp256k1), filled from open.json and posts.json
    build/cube.js         the ASCII cube renderer, pasted into every page where /*CUBE*/ stands
    build/hexicans.html   the money-bets page; build/assets/ holds the HEX and PulseChain logos it draws as ASCII
    build/published/      a page published by hand ahead of its data, shipped as it is until the data changes
                          (see published_ahead)
"""
import hashlib
import html as H
import json, math, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA, BUILD, DEPLOY = ROOT / "data", ROOT / "build", ROOT / "deploy"


def load():
    items = json.loads((DATA / "items.json").read_text(encoding="utf-8"))
    ladder = json.loads((DATA / "ladder.json").read_text(encoding="utf-8"))
    bets = json.loads((DATA / "bets.json").read_text(encoding="utf-8"))
    return items, ladder, bets


def load_cubes():
    cubes = json.loads((DATA / "cubes.json").read_text(encoding="utf-8"))
    posts = json.loads((DATA / "posts.json").read_text(encoding="utf-8"))
    return cubes, posts


def load_open():
    return json.loads((DATA / "open.json").read_text(encoding="utf-8"))


def load_incoming():
    return json.loads((DATA / "incoming.json").read_text(encoding="utf-8"))


def items_block(items):
    return "[\n" + ",\n".join(json.dumps(e, ensure_ascii=False, separators=(",", ":")) for e in items) + "\n]"


def ladder_block(ladder):
    return "{\n" + ",\n".join(f"  {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}" for k, v in ladder.items()) + "\n}"


def cube_js():
    return (BUILD / "cube.js").read_text(encoding="utf-8").rstrip("\n")


def build_exhibit(items, ladder):
    tpl = (BUILD / "template.html").read_text(encoding="utf-8")
    for ph in ("/*ITEMS*/", "/*LADDER*/", "/*CUBE*/"):
        assert tpl.count(ph) == 1, f"template placeholder {ph} missing"
    return (tpl.replace("/*ITEMS*/", items_block(items), 1).replace("/*LADDER*/", ladder_block(ladder), 1)
            .replace("/*CUBE*/", cube_js(), 1))


STATUS = {"won": ("WON", "won"), "lost": ("LOST", "lost"), "incoming": ("INCOMING", "incoming"), "open": ("OPEN", "open")}
MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def day(d):
    """2024-01-15 -> 15 Jan 2024"""
    y, m, dd = d.split("-")
    return f"{int(dd)} {MON[int(m) - 1]} {y}"


def month(d):
    """2026-04 -> Apr 2026"""
    y, m = d.split("-")[:2]
    return f"{MON[int(m) - 1]} {y}"


def who(b):
    c = b["counterparty"]
    name, handle = c.get("name", ""), c.get("handle", "")
    if handle:
        link = f'<a href="https://x.com/{H.escape(handle)}" target="_blank" rel="noopener">@{H.escape(handle)}</a>'
        return f"{H.escape(name)} ({link})" if name else link
    return H.escape(name)


def sources(b):
    return " ".join(f'<a href="{H.escape(s["url"])}" target="_blank" rel="noopener" title="{H.escape(s["label"])}">[{i}]</a>'
                    for i, s in enumerate(b.get("sources", []), 1))


def quote(b):
    q = f'<q>{H.escape(b["claim"])}</q>'
    if b.get("claim_url"):
        q += f' <a class="dim" href="{H.escape(b["claim_url"])}" target="_blank" rel="noopener">[x.com]</a>'
    return q


def trophy_row(b):
    note = f'<br><span class="dim">{H.escape(b["note"])}</span>' if b.get("note") else ""
    page = f' <a href="{H.escape(b["page"])}">[the whole bet]</a>' if b.get("page") else ""
    return (f'<tr id="bet-{H.escape(b["id"])}"><td class="n">#{b["n"]}</td><td class="when">{day(b["announced"])}</td>'
            f'<td>{who(b)}</td><td class="bet">{quote(b)}{note}{page}</td><td class="src">{sources(b)}</td></tr>')


def open_row(b):
    note = f'<br><span class="dim">{H.escape(b["note"])}</span>' if b.get("note") else ""
    return (f'<li id="bet-{H.escape(b["id"])}"><span class="when">{day(b["opened"])} <span class="dim">→ {day(b["settles"])}</span></span>'
            f'<span>{who(b)}: {quote(b)}{note} <span class="src">{sources(b)}</span></span></li>')


def open_card(b):
    """One open bet on the front page: its row, the link to its page, and what the page holds."""
    page = H.escape(b["page"])
    return f"""      <div class="box dbl open-card">
        <span class="box-t">#tungsten-bet</span><span class="box-t r">open until {b["settles"][:4]}</span>
        <ol class="open-list">
{open_row(b)}
        </ol>
        <a class="big-link" href="{page}">[ tungsten.bet{page} ]</a>
        <p>{H.escape(b["blurb"])}</p>
      </div>"""


def incoming_card(b, title):
    """One cube that is owed but has not arrived, on the front page: who owes it, the link to its page, and the bet."""
    page = H.escape(b["page"])
    return f"""      <div class="box dbl open-card">
        <span class="box-t">#tungsten-bet</span><span class="box-t r">settled {month(b["settled"])}, cube not here yet</span>
        <ol class="open-list">
<li id="bet-{H.escape(b["id"])}"><span class="when">{day(b["opened"])} <span class="dim">→ {month(b["settled"])}</span></span><span>{who(b)}: {H.escape(title)}</span></li>
        </ol>
        <a class="big-link" href="{page}">[ tungsten.bet{page} ]</a>
        <p>{H.escape(b["blurb"])}</p>
      </div>"""


def incoming_section(bets):
    """The front page's section for cubes that are owed. Nothing at all when none is."""
    owed = [b for b in bets if b["status"] == "incoming"]
    if not owed:
        return ""
    titles = {c["bet"]: c["title"] for c in load_incoming()}
    return f"""  <section aria-labelledby="inc-h">
    <h2 class="rule-h" id="inc-h"><span>Incoming</span><span class="fill" aria-hidden="true"></span></h2>
    <div class="open-cards">
{chr(10).join(incoming_card(b, titles[b["id"]]) for b in owed)}
    </div>
  </section>

"""


def slot(n, b):
    """One cube in the pyramid. Each links to its own page."""
    handle = H.escape(b["counterparty"]["handle"])
    if b["status"] == "open":
        href, cls, when = H.escape(b["page"]), "slot wip", "in progress"
    elif b["status"] == "incoming":
        href, cls, when = H.escape(b["page"]), "slot wip", "incoming"
    else:
        href, cls, when = H.escape(b["page"]), "slot", day(b["announced"]).split(" ", 1)[1]
    return (f'<a class="{cls}" href="{href}"><canvas class="cubelet" aria-hidden="true"></canvas>'
            f'<span class="cap"><b>#{n}</b> @{handle}<br><span class="dim">{when}</span></span></a>')


def shelf(bets):
    """The won cubes, oldest at the base, stacked as a pyramid; then the cubes owed but not here yet; the open
    bets sit on top, still in progress.
    Tiers are emitted bottom first (CSS reverses them), so the reading order runs #1, #2, #3 ..."""
    won = sorted((b for b in bets if b["status"] == "won"), key=lambda b: b["n"])
    cubes = won + [b for b in bets if b["status"] == "incoming"] + [b for b in bets if b["status"] == "open"]
    base = 1
    while base * (base + 1) // 2 < len(cubes):
        base += 1
    tiers, i = [], 0
    for width in range(base, 0, -1):
        row = cubes[i:i + width]
        if row:
            tiers.append('<div class="tier">' + "".join(slot(i + j + 1, b) for j, b in enumerate(row)) + "</div>")
        i += width
    cls = "tiers tight" if base > 3 else "tiers"  # past three across, the captions put the number on its own line
    return f'<div class="{cls}" style="--base:{base}">' + "\n".join(tiers) + "</div>"


def record(bets):
    return {k: sum(1 for b in bets if b["status"] == k) for k in STATUS}


def build_root(bets):
    tpl = (BUILD / "root.html").read_text(encoding="utf-8")
    style = stylesheet()
    for ph in ("/*STYLE*/", "/*SHELF*/", "/*TROPHIES*/", "/*INCOMING*/", "/*OPEN*/", "/*RECORD*/", "/*SOURCES*/", "/*CUBE*/"):
        assert tpl.count(ph) == 1, f"root placeholder {ph} missing"
    n = record(bets)
    tally = (f'<b>{n["won"]}</b> cubes won &nbsp;·&nbsp; <b class="{"hot" if n["lost"] else ""}">{n["lost"]}</b> lost'
             + (f' &nbsp;·&nbsp; <b>{n["incoming"]}</b> incoming' if n["incoming"] else "")
             + f' &nbsp;·&nbsp; <b>{n["open"]}</b> open')
    won = sorted((b for b in bets if b["status"] == "won"), key=lambda b: b["n"])
    lost = [b for b in bets if b["status"] == "lost"]
    trophies = "\n".join(trophy_row(b) for b in won + lost)
    opened = "\n".join(open_card(b) for b in bets if b["status"] == "open")
    seen, srcs = set(), []
    for b in bets:
        for s in b.get("sources", []):
            if s["url"] not in seen:
                seen.add(s["url"])
                srcs.append(f'<li><a href="{H.escape(s["url"])}" target="_blank" rel="noopener">{H.escape(s["label"])}</a> <span class="dim">{H.escape(s["url"])}</span></li>')
    return (tpl.replace("/*STYLE*/", style, 1).replace("/*TROPHIES*/", trophies, 1).replace("/*INCOMING*/\n", incoming_section(bets), 1).replace("/*OPEN*/", opened, 1)
            .replace("/*RECORD*/", tally, 1).replace("/*SOURCES*/", "\n".join(srcs), 1)
            .replace("/*SHELF*/", shelf(bets), 1).replace("/*CUBE*/", cube_js(), 1))


def stylesheet():
    return re.search(r"<style>\n(.*?)\n</style>", (BUILD / "template.html").read_text(encoding="utf-8"), re.S).group(1)


def x_link(url):
    return f'<a class="x" href="{H.escape(url)}" target="_blank" rel="noopener">[x.com]</a>'


def term_row(t, posts):
    body = H.escape(t.get("pre", ""))
    if t.get("quote"):
        body += f'<q>{H.escape(t["quote"])}</q>'
    body += H.escape(t.get("after", ""))
    if t.get("post"):
        body += " " + x_link(posts[t["post"]]["url"])
    return f'        <dt>{H.escape(t["k"])}</dt><dd>{body}</dd>'


def log_row(e, posts):
    if "sys" in e:
        detail = f', {H.escape(e["detail"])}' if e.get("detail") else ""
        return f'        <li class="sys"><span class="ts"></span><span class="msg">-!- <b>{H.escape(e["sys"])}</b>{detail}</span></li>'
    p = posts[e["post"]]
    msg = H.escape(e.get("excerpt", p["text"])).replace("[…]", '<span class="gap">[…]</span>')
    if e.get("note"):
        msg += f' <span class="gap">[{H.escape(e["note"])}]</span>'
    nick = "nick" if p["user"] == "ercwl" else "nick j"
    return (f'        <li><a class="ts" href="{H.escape(p["url"])}" target="_blank" rel="noopener">{p["at"]}</a>'
            f'<span class="{nick}">&lt;{H.escape(p["user"])}&gt;</span><span class="msg">{msg}</span></li>')


def collection_nav(bets, cubes, here):
    """The list at the foot of every bet page: each cube won, then the cubes owed but not here yet, then the bets
    still open. `here` is the bet the page is about."""
    nav = []
    for w in sorted((b for b in bets if b["status"] == "won"), key=lambda b: b["n"]):
        cw = next(x for x in cubes if x["bet"] == w["id"])
        label = H.escape(w["counterparty"].get("name") or "@" + w["counterparty"]["handle"]) + f' <span class="dim">· {H.escape(cw["title"])}</span>'
        if w["id"] == here:
            nav.append(f'        <li><span class="n">#{w["n"]}</span><span aria-current="page">{label} <span class="here">(this page)</span></span></li>')
        else:
            nav.append(f'        <li><span class="n">#{w["n"]}</span><a href="{H.escape(w["page"])}">{label}</a></li>')
    owed = [b for b in bets if b["status"] == "incoming"]
    titles = {c["bet"]: c["title"] for c in load_incoming()} if owed else {}
    for i in owed:
        label = H.escape(i["counterparty"].get("name") or "@" + i["counterparty"]["handle"]) + f' <span class="dim">· {H.escape(titles[i["id"]])}</span>'
        if i["id"] == here:
            nav.append(f'        <li><span class="n">next</span><span aria-current="page">{label} <span class="here">(this page, incoming)</span></span></li>')
        else:
            nav.append(f'        <li><span class="n">next</span><a href="{H.escape(i["page"])}">{label} <span class="dim">· incoming</span></a></li>')
    for o in (b for b in bets if b["status"] == "open"):
        label = H.escape(o["counterparty"].get("name") or "@" + o["counterparty"]["handle"]) + ' <span class="dim">· still open, not a cube yet</span>'
        if o["id"] == here:
            nav.append(f'        <li><span class="n">open</span><span aria-current="page">{label} <span class="here">(this page)</span></span></li>')
        else:
            nav.append(f'        <li><span class="n">open</span><a href="{H.escape(o["page"])}">{label}</a></li>')
    return "\n".join(nav)


def build_cube_pages(bets, cubes, posts):
    """One page per won cube, at tungsten.bet/<route>."""
    tpl = (BUILD / "cube.html").read_text(encoding="utf-8")
    by_bet = {b["id"]: b for b in bets}
    won = sorted((b for b in bets if b["status"] == "won"), key=lambda b: b["n"])
    total = len(won)
    pages = {}
    for c in cubes:
        b = by_bet[c["bet"]]
        name = b["counterparty"].get("name") or "@" + b["counterparty"]["handle"]
        fill = {
            "/*TITLE*/": H.escape(f'Cube #{b["n"]}: {c["title"]} · tungsten.bet'),
            "/*DESC*/": H.escape(c["lede"]),
            "/*ROUTE*/": H.escape(c["route"]),
            "/*CAP*/": f'cube #{b["n"]} of {total}',
            "/*KICKER*/": f'Eric Wall\'s tungsten cube #{b["n"]}',
            "/*H1*/": H.escape(c["title"]),
            "/*LEDE*/": H.escape(c["lede"]),
            "/*META*/": f'Won from {who(b)}. Announced {day(b["announced"])}.',
            "/*TERMS*/": "\n".join(term_row(t, posts) for t in c["terms"]),
            "/*LOG*/": "\n".join(log_row(e, posts) for e in c["log"]),
            "/*NAV*/": collection_nav(bets, cubes, c["bet"]),
            "/*TURN*/": f'{0.4 + b["n"] * 1.37:.2f}',
            "/*STYLE*/": stylesheet(),
        }
        html = tpl
        for ph, v in fill.items():
            assert html.count(ph) == 1, f"cube placeholder {ph} missing"
            html = html.replace(ph, v, 1)
        assert html.count("/*CUBE*/") == 1, "cube placeholder /*CUBE*/ missing"
        pages[DEPLOY / f'{c["route"]}.html'] = html.replace("/*CUBE*/", cube_js(), 1)
    return pages


STORY_CSS = """
/* an incoming cube's page: the story */
.story { list-style: none; margin: 0; padding: 0; display: grid; gap: 30px; max-width: 76ch; }
.beat { display: grid; gap: 10px; }
.beat h3 { margin: 0; font-family: var(--pixel); font-weight: 400; font-size: 28px; line-height: 1; text-shadow: var(--glow); }
.beat h3 .when { font-family: var(--mono); font-size: 12px; color: var(--dim); text-shadow: none; margin-left: 1ch; white-space: nowrap; }
.beat p { max-width: 70ch; }
.ex { margin: 4px 0 0; display: grid; gap: 6px; justify-items: start; }
.ex a { display: block; background: none; }
.ex img { display: block; max-width: 100%; height: auto; border: 1px solid var(--rule); background: #000;
  filter: sepia(1) saturate(1.9) hue-rotate(-14deg) brightness(0.92) contrast(1.08); }
.ex a:hover img, .ex a:focus-visible img { filter: none; }
.ex.small img { max-width: 240px; }
.ex figcaption { font-size: 12px; line-height: 1.45; color: var(--dim); max-width: 64ch; }
.story-note { color: var(--dim); font-size: 13px; max-width: 70ch; }
@media (max-width: 720px) { .beat h3 { font-size: 24px; } .ex.small img { max-width: 200px; } }"""


def story_beat(b, route):
    ex = ""
    if b.get("ex"):
        e = b["ex"]
        ex = (f'<figure class="ex {H.escape(e["cls"])}"><a href="{H.escape(e["href"])}" target="_blank" rel="noopener">'
              f'<img src="/img/{H.escape(route)}/{H.escape(e["file"])}" alt="{H.escape(e["alt"])}" loading="lazy"></a>'
              f'<figcaption>{H.escape(e["cap"])}</figcaption></figure>')
    return (f'      <li class="beat"><h3>{H.escape(b["label"])} <a class="when" href="{H.escape(b["url"])}" target="_blank" rel="noopener">[{H.escape(b["when"])}]</a></h3>'
            f'<p>{H.escape(b["text"])}</p>{ex}</li>')


def build_incoming_pages(bets, cubes, incoming):
    """One page per bet that is settled while its cube has not arrived, at tungsten.bet/<route>. Such a bet has
    no public thread to quote, so the page tells it in its own words: the terms, then the story, each date
    linked to its source. The page is the cube page with the story where the thread would be."""
    tpl = (BUILD / "cube.html").read_text(encoding="utf-8")
    by_bet = {b["id"]: b for b in bets}
    order = [b["id"] for b in sorted((b for b in bets if b["status"] == "won"), key=lambda b: b["n"])] + [b["id"] for b in bets if b["status"] == "incoming"]
    pages = {}
    for c in incoming:
        b = by_bet[c["bet"]]
        y, m, d = c["as_of"].split("-")
        terms = c["terms"] + [{"k": "status", "text": f"Incoming. Not received as of {int(d)} {MON_LONG[int(m) - 1]} {y}."}]
        story = c["story"]
        fill = {
            "/*TITLE*/": H.escape(f'Incoming cube: {c["title"]} · tungsten.bet'),
            "/*DESC*/": H.escape(c["lede"]),
            "/*ROUTE*/": H.escape(c["route"]),
            "/*CAP*/": "incoming, not received yet",
            "/*KICKER*/": "An incoming tungsten cube",
            "/*H1*/": H.escape(c["title"]),
            "/*LEDE*/": H.escape(c["lede"]),
            "/*META*/": f"Owed by {who(b)}. Not in the collection until it arrives.",
            "/*TERMS*/": "\n".join(f'        <dt>{H.escape(t["k"])}</dt><dd>{H.escape(t["text"])}</dd>' for t in terms),
            "/*LOG*/": "",
            "/*NAV*/": collection_nav(bets, cubes, c["bet"]),
            "/*TURN*/": f'{0.4 + (order.index(b["id"]) + 1) * 1.37:.2f}',
            "/*STYLE*/": stylesheet() + "\n" + STORY_CSS,
        }
        html = tpl
        for ph, v in fill.items():
            assert html.count(ph) == 1, f"cube placeholder {ph} missing"
            html = html.replace(ph, v, 1)
        assert html.count("/*CUBE*/") == 1, "cube placeholder /*CUBE*/ missing"
        html = html.replace("/*CUBE*/", cube_js(), 1)
        # The thread section becomes the story.
        a = html.index('  <section aria-labelledby="log-h">')
        z = html.index("  </section>\n", a) + len("  </section>\n")
        html = html[:a] + f"""  <section aria-labelledby="story-h">
    <h2 class="rule-h" id="story-h"><span>{H.escape(story["title"])}</span><span class="fill" aria-hidden="true"></span></h2>
    <ol class="story">
{chr(10).join(story_beat(x, c["route"]) for x in story["beats"])}
    </ol>
    <p class="story-note">{H.escape(story["note"])}</p>
  </section>
""" + html[z:]
        for old, new in (
            ('<span class="box-t r">from x.com</span>', '<span class="box-t r">from Eric\'s records</span>'),
            ("Cubes.make(document.getElementById('cube'), { heat: 0.55,", "Cubes.make(document.getElementById('cube'), { heat: 1,"),
        ):
            assert html.count(old) == 1, f"cube template lost {old[:40]!r}"
            html = html.replace(old, new, 1)
        pages[DEPLOY / f'{c["route"]}.html'] = html
    return pages


SUP = re.compile(r"(?<=\d)\^([\d.]*\d)")
URL = re.compile(r"https?://[^\s<]+")


def rich(text):
    """Escaped text with 2^90 set as a superscript, for the page's own words and for a transcribed document.
    Posts are never passed through this: a post that types 2^90 keeps it."""
    return SUP.sub(r"<sup>\1</sup>", H.escape(text))


def rich_term_row(t, posts):
    body = rich(t.get("pre", ""))
    if t.get("quote"):
        body += f'<q>{H.escape(t["quote"])}</q>'
    body += rich(t.get("after", ""))
    if t.get("post"):
        body += " " + x_link(posts[t["post"]]["url"])
    return f'        <dt>{H.escape(t["k"])}</dt><dd>{body}</dd>'


def rich_log_row(e, posts):
    """A thread line on an open-bet page: as log_row, plus links that work, and a post that is only pictures."""
    if "sys" in e or not (e.get("media") or URL.search(e.get("excerpt", posts[e["post"]]["text"]))):
        return log_row(e, posts)
    p = posts[e["post"]]
    if e.get("media"):
        msg = f'<span class="gap">[{H.escape(e["media"])}]</span>'
    else:
        msg = URL.sub(lambda m: f'<a href="{m.group(0)}" target="_blank" rel="noopener">{m.group(0)}</a>',
                      H.escape(e.get("excerpt", p["text"]))).replace("[…]", '<span class="gap">[…]</span>')
    if e.get("note"):
        msg += f' <span class="gap">[{H.escape(e["note"])}]</span>'
    nick = "nick" if p["user"] == "ercwl" else "nick j"
    return (f'        <li><a class="ts" href="{H.escape(p["url"])}" target="_blank" rel="noopener">{p["at"]}</a>'
            f'<span class="{nick}">&lt;{H.escape(p["user"])}&gt;</span><span class="msg">{msg}</span></li>')


def doc_items(items, pad):
    out = [f'{pad}<ul>']
    for it in items:
        head = f'<b>{rich(it["head"])}</b> ' if it.get("head") else ""
        sub = ("\n" + doc_items(it["items"], pad + "    ") + f'\n{pad}  ') if it.get("items") else ""
        out.append(f'{pad}  <li>{head}{rich(it["text"])}{sub}</li>')
    out.append(f'{pad}</ul>')
    return "\n".join(out)


def doc_strings(doc):
    """Every piece of text a transcribed document shows, for the check against the post's image_text."""
    def walk(x):
        if isinstance(x, str):
            yield x
        elif isinstance(x, list):
            for y in x:
                yield from walk(y)
        elif isinstance(x, dict):
            for k, v in x.items():
                if k in ("text", "head", "n", "label", "cols", "rows", "items", "blocks"):
                    yield from walk(v)
    for page in doc["pages"]:
        yield from walk(page)


def doc_html(doc, posts):
    """A document posted as pictures, set as text block by block, then the pictures themselves."""
    post = posts[doc["post"]]
    pad, out = "        ", []
    for i, page in enumerate(doc["pages"], 1):
        rows = []
        for b in page["blocks"]:
            t = b["t"]
            if t == "title":
                rows.append(f'<h3>{rich(b["text"])}</h3>')
            elif t == "sub":
                rows.append(f'<p class="dsub">{rich(b["text"])}</p>')
            elif t == "head":
                rows.append(f'<h4>{rich(b["text"])}</h4>')
            elif t == "term":
                rows.append(f'<div class="term"><span class="n">{H.escape(b["n"])}</span><p><b>{rich(b["head"])}</b> {rich(b["text"])}</p></div>')
            elif t == "para":
                head = f'<b>{rich(b["head"])}</b> ' if b.get("head") else ""
                rows.append(f'<p>{head}{rich(b["text"])}</p>')
            elif t == "route":
                inner = f'<p><b>{rich(b["head"])}</b> {rich(b["text"])}</p>'
                if b.get("items"):
                    inner += "\n" + doc_items(b["items"], pad + "    ") + "\n" + pad + "  "
                rows.append(f'<div class="route">{inner}</div>')
            elif t == "list":
                rows.append(doc_items(b["items"], pad + "  ").lstrip())
            elif t == "table":
                head = "".join(f"<th>{rich(c)}</th>" for c in b["cols"])
                body = "".join("<tr>" + "".join(f'<td data-l="{H.escape(k)}">{rich(c)}</td>' for k, c in zip(b["cols"], r)) + "</tr>" for r in b["rows"])
                rows.append(f'<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>')
            else:
                raise ValueError(f"unknown document block {t!r}")
        rows.append(f'<p class="pg">{H.escape(page["label"])}</p>')
        out.append(f'{pad}<div class="doc" id="page-{i}">\n' + "\n".join(f"{pad}  {r}" for r in rows) + f'\n{pad}</div>')
    pics = "".join(
        f'<a href="{H.escape(post["url"])}/photo/{i}" target="_blank" rel="noopener"><img src="/img/{H.escape(doc["dir"])}/{H.escape(page["file"])}" '
        f'alt="{H.escape(page["alt"])}" width="{page["w"]}" height="{page["h"]}" loading="lazy"></a>'
        for i, page in enumerate(doc["pages"], 1))
    out.append(f'{pad}<figure class="pages"><div class="row">{pics}</div><figcaption>{H.escape(doc["caption"])} '
               f'{x_link(post["url"])}</figcaption></figure>')
    return "\n".join(out)


BITS_PER_C = math.sqrt(256 * math.log(2) * math.log(256 * math.log(2))) / math.log(2)  # log2 of L_q[1/2, c] at q = 2^256, per unit of c
LO, HI = 64, 160  # the bits the chart spans


def leading_bits(c):
    """The leading term of L_q[1/2, c] = exp((c + o(1)) sqrt(ln q ln ln q)) at q = 2^256, in bits, with the o(1) dropped."""
    return c * BITS_PER_C


def src_links(sources):
    return " ".join(f'<a class="x" href="{H.escape(s["url"])}"{"" if s["url"].startswith("/") else " target=\"_blank\" rel=\"noopener\""}>[{H.escape(s["label"])}]</a>'
                    for s in sources)


def bar_row(when, name, bits, cls="", note=""):
    pct = lambda b: f"{(min(max(b, LO), HI) - LO) / (HI - LO) * 100:.2f}%"
    return (f'        <li class="{cls}"><span class="b-when">{H.escape(when)}</span><span class="b-name">{rich(name)}</span>'
            f'<span class="b-track"><span class="b-bar" style="width:{pct(bits)}"></span></span>'
            f'<span class="b-val">2<sup>{bits:.{0 if bits == int(bits) else 1}f}</sup>{note}</span></li>')


def progress_html(pr):
    """Since the bet: where it stands, the leading term of each published attack against the 90-bit line, then each result in full."""
    pct = lambda b: f"{(b - LO) / (HI - LO) * 100:.2f}%"
    standing = "\n".join(f'          <dt>{H.escape(t["k"])}</dt><dd>{rich(t["text"])}</dd>' for t in pr["standing"])
    rows = [bar_row("today", "Pollard's rho, generic", 128, "rho", ' <span class="dim">· in full</span>')]
    for st in pr["steps"]:
        rows.append(bar_row(day(st["date"]), f'{st["name"]} · L[1/2, {st["c"]}]', leading_bits(st["cv"]), "hot" if leading_bits(st["cv"]) <= 90 else "",
                            f' <span class="dim">· {rich(st["full_short"])}</span>' if st.get("full_short") else ""))
    axis = "".join(f'<span style="left:{pct(b)}">{b}</span>' for b in (64, 90, 128, 160))
    rows.append(f'        <li class="axis" aria-hidden="true"><span></span><span></span><span class="b-ticks">{axis}</span><span class="dim">bits</span></li>')
    chart = f"""      <div class="box dbl">
        <span class="box-t">bits.txt</span><span class="box-t r">secp256k1 · 256 bits</span>
        <ol class="bits" style="--l90:{pct(90)};--l128:{pct(128)}">
{chr(10).join(rows)}
        </ol>
        <p class="b-note dim">{rich(pr["chart_note"])} The red line is the bet's 90 bits; the dashed line is Pollard's rho.</p>
      </div>"""
    items = []
    for st in pr["steps"]:
        b = leading_bits(st["cv"])
        items.append(f"""        <li class="step">
          <h3><span class="dim">{day(st["date"])}</span> {H.escape(st["who"])}</h3>
          <dl class="kv terms">
            <dt>constant</dt><dd><b>L[1/2, {H.escape(st["c"])}]</b> on {H.escape(st["curves"])}</dd>
            <dt>claim</dt><dd>{rich(st["claim"])}</dd>
            <dt>at 256 bits</dt><dd>leading term 2<sup>{b:.1f}</sup>{' <b class="hot">· under 90</b>' if b <= 90 else ""}. Full cost: {rich(st["full"])}</dd>
            <dt>status</dt><dd>{rich(st["verification"])}</dd>
            <dt>caveat</dt><dd class="cav">{rich(st["caveat"])}</dd>
            <dt>sources</dt><dd>{src_links(st["sources"])}</dd>
          </dl>
        </li>""")
    bf = pr["before"]
    before = "\n".join(f'        <li><span class="ts">{day(r["date"])}</span><span class="msg">{rich(r["text"])} {src_links(r["sources"])}</span></li>' for r in bf["rows"])
    return f"""  <section aria-labelledby="progress-h">
    <h2 class="rule-h" id="progress-h"><span>{H.escape(pr["title"])}</span><span class="fill" aria-hidden="true"></span></h2>
    <p class="sub">{rich(pr["intro"])}</p>
    <div class="stack">
      <div class="box dbl">
        <span class="box-t">progress.txt</span><span class="box-t r">as of {day(pr["as_of"])}</span>
        <dl class="kv terms">
{standing}
        </dl>
      </div>
{chart}
      <div class="box dbl">
        <span class="box-t">#results</span><span class="box-t r">oldest first</span>
        <ol class="steps">
{chr(10).join(items)}
        </ol>
      </div>
      <div class="box">
        <span class="box-t">{H.escape(bf["title"].lower())}</span><span class="box-t r">before 10 Dec 2026</span>
        <p class="b-note dim">{rich(bf["intro"])}</p>
        <ol class="log before">
{before}
        </ol>
      </div>
    </div>
  </section>"""


def build_open_pages(bets, cubes, opens, posts):
    """One page per open bet that is a thread, at tungsten.bet/<route>: the terms, the thread, and whatever was
    written beside it (terms someone else proposed, the people who asked to join)."""
    tpl = (BUILD / "bet.html").read_text(encoding="utf-8")
    by_bet = {b["id"]: b for b in bets}
    order = [b["id"] for b in bets if b["status"] != "lost"]
    pages = {}
    for o in opens:
        b = by_bet[o["bets"][0]]
        more = []
        side = o.get("side")
        if side:
            doc = dict(side["doc"], dir=o["route"])
            side_progress = ""
            if side.get("progress"):
                side_progress = f"""      <div class="box dbl">
        <span class="box-t">{H.escape(side["id"])}-progress.txt</span><span class="box-t r">measured on these terms</span>
        <dl class="kv terms">
{chr(10).join("  " + rich_term_row(t, posts) for t in side["progress"])}
        </dl>
        <p class="b-note dim">The results themselves, with sources, are under <a href="#progress-h">Since the bet</a>.</p>
      </div>
"""
            more.append(f"""  <section aria-labelledby="{H.escape(side["id"])}-h">
    <h2 class="rule-h" id="{H.escape(side["id"])}-h"><span>{H.escape(side["title"])}</span><span class="fill" aria-hidden="true"></span></h2>
    <p class="sub">{H.escape(side["intro"])}</p>
    <div class="stack">
      <div class="box dbl">
        <span class="box-t">{H.escape(side["box"])}</span><span class="box-t r">where it stands</span>
        <dl class="kv terms">
{chr(10).join("  " + rich_term_row(t, posts) for t in side["standing"])}
        </dl>
      </div>
{side_progress}      <div class="box dbl">
        <span class="box-t">the two pages</span><span class="box-t r">set as text</span>
{doc_html(doc, posts)}
      </div>
      <div class="box dbl">
        <span class="box-t">#fine-print</span><span class="box-t r">x.com · times UTC</span>
        <ol class="log wide">
{chr(10).join("  " + rich_log_row(e, posts) for e in side["log"])}
        </ol>
      </div>
    </div>
  </section>""")
        asked = o.get("asked")
        if asked:
            more.append(f"""  <section aria-labelledby="asked-h">
    <h2 class="rule-h" id="asked-h"><span>{H.escape(asked["title"])}</span><span class="fill" aria-hidden="true"></span></h2>
    <p class="sub">{H.escape(asked["intro"])}</p>
    <div class="box dbl">
      <span class="box-t">{H.escape(asked["box"])}</span><span class="box-t r">x.com · times UTC</span>
      <ol class="log wide">
{chr(10).join(rich_log_row(e, posts) for e in asked["log"])}
      </ol>
    </div>
  </section>""")
        fill = {
            "/*TITLE*/": H.escape(f'Open bet: {o["title"]} · tungsten.bet'),
            "/*DESC*/": H.escape(o["lede"]),
            "/*ROUTE*/": H.escape(o["route"]),
            "/*CAP*/": "open, not a cube yet",
            "/*KICKER*/": "Eric Wall's tungsten cube bet, still open",
            "/*H1*/": H.escape(o["title"]),
            "/*LEDE*/": H.escape(o["lede"]),
            "/*META*/": f'Against {who(b)}. Offered {day(b["opened"])}, settles {day(b["settles"])}. This page is the record as of {day(o["as_of"])}.',
            "/*TERMS*/": "\n".join(rich_term_row(t, posts) for t in o["terms"]),
            "/*LOG*/": "\n".join(rich_log_row(e, posts) for e in o["log"]),
            "/*MORE*/": "\n\n".join(more),
            "/*PROGRESS*/": progress_html(o["progress"]) if o.get("progress") else "",
            "/*NAV*/": collection_nav(bets, cubes, b["id"]),
            "/*ASOF*/": day(o["as_of"]),
            "/*TURN*/": f'{0.4 + (order.index(b["id"]) + 1) * 1.37:.2f}',
            "/*STYLE*/": stylesheet(),
        }
        html = tpl
        for ph, v in fill.items():
            assert html.count(ph) == 1, f"bet placeholder {ph} missing"
            html = html.replace(ph, v, 1)
        assert html.count("/*CUBE*/") == 1, "bet placeholder /*CUBE*/ missing"
        pages[DEPLOY / f'{o["route"]}.html'] = html.replace("/*CUBE*/", cube_js(), 1)
    return pages


MON_LONG = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def load_hexicans():
    bets = json.loads((DATA / "hexicans.json").read_text(encoding="utf-8"))
    pls = json.loads((DATA / "pls_daily.json").read_text(encoding="utf-8"))
    return bets, pls


def data_uri(path):
    import base64
    return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode()


PLS_STOPS = [(0, 212, 255), (59, 91, 255), (138, 0, 255), (230, 0, 230), (255, 42, 85)]


def grad(stops, f):
    f = max(0.0, min(1.0, f)) * (len(stops) - 1)
    i = min(int(f), len(stops) - 2)
    a, b, t = stops[i], stops[i + 1], f - i
    return "#%02x%02x%02x" % tuple(round(a[k] + (b[k] - a[k]) * t) for k in range(3))


def pls_chart(prices, deadlines):
    """PLS daily price on a log scale against the $0.001 line, as coloured characters."""
    import math
    W, H = 60, 13
    lo, hi = math.log10(1e-5), math.log10(2e-3)
    step = (hi - lo) / (H - 1)
    rowof = lambda v: max(0, min(H - 1, round((math.log10(max(v, 1e-9)) - lo) / step)))
    per = len(prices) / W
    cols = []
    for c in range(W):
        chunk = prices[int(c * per):int((c + 1) * per)] or prices[-1:]
        cols.append((chunk[0][0], chunk[-1][0], max(v for _, v in chunk)))
    r_line, r_sac = rowof(1e-3), rowof(1e-4)
    sp = lambda cls, t: f'<span class="{cls}">{t}</span>'
    out = []
    for r in range(H - 1, -1, -1):
        label = {r_line: "$0.001 ", r_sac: "0.0001 ", 0: "0.00001"}.get(r, "       ")
        row = sp("ax", label + ("┤" if r in (r_line, r_sac, 0) else "│"))
        for c, (_, _, v) in enumerate(cols):
            h, col = rowof(v), grad(PLS_STOPS, c / (W - 1))
            if r == h:
                row += f'<span style="color:{col}">█</span>'
            elif r < h:
                row += f'<span style="color:{col};opacity:.4">▒</span>'
            elif r == r_line:
                row += sp("line", "━")
            elif r == r_sac:
                row += sp("sac", "┄")
            else:
                row += " "
        if r == r_line:
            row += sp("line", " 10×")
        out.append(row)
    out.append(sp("ax", "       └" + "─" * W))
    marks = [" "] * W
    for d in deadlines:
        for c, (a, b, _) in enumerate(cols):
            if a <= d <= b or (c == W - 1 and d > b):
                marks[c] = sp("dl", "▲"); break
    out.append("        " + "".join(marks))
    yrs = [" "] * W
    for c, (a, _, _) in enumerate(cols):
        if c == 0 or a[5:7] == "01" and cols[c - 1][0][:4] != a[:4]:
            lab = a[:7] if c == 0 else a[:4]
            for j, ch in enumerate(lab):
                if c + j < W: yrs[c + j] = ch
    out.append("        " + sp("ax", "".join(yrs)))
    top = max(prices, key=lambda x: x[1])
    return "\n".join(out), top


def hx_day(d):
    y, m, dd = d.split("-")
    return f"{int(dd)} {MON[int(m) - 1]} {y}"


def published_ahead(name):
    """A page that was published by hand ahead of its data, or None.

    build/published/<name>.html is the page as the live site served it, and build/published/<name>.json
    lists the data files it was ahead of, with the sha256 each had then. While those files are unchanged
    the build ships the published page as it is, so a deploy from this repository takes nothing down.
    As soon as one of them changes, the data is the source of truth again and this returns None."""
    meta, page = BUILD / "published" / f"{name}.json", BUILD / "published" / f"{name}.html"
    if not (meta.exists() and page.exists()):
        return None
    ahead_of = json.loads(meta.read_text(encoding="utf-8"))["ahead_of"]
    if all(hashlib.sha256((ROOT / f).read_bytes()).hexdigest() == h for f, h in ahead_of.items()):
        return page.read_text(encoding="utf-8")
    return None


def build_hexicans(posts):
    ahead = published_ahead("hexicans")
    if ahead is not None:
        return ahead
    bets, pls = load_hexicans()
    tpl = (BUILD / "hexicans.html").read_text(encoding="utf-8")
    bets = sorted(bets, key=lambda b: (not b.get("featured"), b["entered"], -b["stake"]))
    total = sum(b["stake"] for b in bets)
    n_bets = sum(len(b["bet"]) for b in bets)
    chips = "".join(f'<span class="{"h" if b["camp"] == "hex" else "p"}">■</span>' * len(b["bet"]) for b in bets)
    got = sum(b.get("paid_amount") or 0 for b in bets)
    def who_paid(b):
        return H.escape(b["who"]["name"]) + (" paid in full" if b["paid"] is True else " paid ${:,} and stopped".format(b["paid_amount"]))
    names = lambda xs: " and ".join(", ".join(xs[:-1]) and [", ".join(xs[:-1]), xs[-1]] or xs)
    full = [H.escape(b["who"]["name"]) for b in bets if b["paid"] is True]
    part = [f'{H.escape(b["who"]["name"])} paid ${b["paid_amount"]:,} and stopped' for b in bets if b["paid"] == "partial"]
    nope = [H.escape(b["who"]["name"]) for b in bets if b["paid"] is False]
    unk = [H.escape(b["who"]["name"]) for b in bets if b["paid"] is None]
    parts = ([f"{names(full)} paid in full"] if full else []) + part + ([f"{names(nope)} didn't pay"] if nope else []) + ([f"nothing from {names(unk)}"] if unk else [])
    answer = f'<span class="answer">${got:,}</span> <span class="dim">of ${total:,}. ' + "; ".join(parts).capitalize()[0:1] + "; ".join(parts)[1:] + '.</span>'
    on_hex = sum(len(b["bet"]) for b in bets if b["camp"] == "hex")
    tally = posts["1872772808927002626"]
    tally2 = posts["2002853720808468733"]
    score = f"""      <dl class="score">
        <dt>bets</dt><dd><span class="big">{n_bets}</span> <span class="chips" aria-hidden="true">{chips}</span> <span class="dim">{on_hex} on HEX, {n_bets - on_hex} on PulseChain</span></dd>
        <dt>staked against Eric</dt><dd><span class="big">${total:,}</span> <span class="dim">plus one pair of panties, delivered</span></dd>
        <dt>won by Eric</dt><dd><span class="big">{n_bets} of {n_bets}</span></dd>
        <dt>paid</dt><dd>{answer}</dd>
        <dt>Eric, December 2024</dt><dd><q>{" / ".join(H.escape(x.strip()) for x in tally["text"].split(chr(10))[2:] if x.strip())}</q> <a class="x" href="{H.escape(tally["url"])}" target="_blank" rel="noopener">[x]</a></dd>
        <dt>Eric, December 2025</dt><dd><q>{" / ".join(H.escape(x.strip()) for x in tally2["text"].split(chr(10)) if x.strip())}</q> <a class="x" href="{H.escape(tally2["url"])}" target="_blank" rel="noopener">[x]</a></dd>
      </dl>"""
    deadlines = sorted({b["deadline"] for b in bets if b["camp"] == "pls" and b.get("asset", "PLS") == "PLS"})
    chart, top = pls_chart(pls["prices"], deadlines)
    chart_alt = (f"PLS daily price from {hx_day(pls['prices'][0][0])} to {hx_day(pls['prices'][-1][0])} on a log scale. "
                 f"Its highest was ${top[1]:.6f} on {hx_day(top[0])}, its first week. It never reached the $0.001 line.")
    key = ("━ $0.001, ten times the sacrifice price. ┄ $0.0001, the sacrifice price. ▲ deadlines: "
           + ", ".join(hx_day(d) for d in deadlines) + f". Highest ever: ${top[1]:.6f}, on {hx_day(top[0])}.")
    def quote(t):
        p = posts[t["post"]]
        url = p.get("archive") or p["url"]
        return (f'<q>{H.escape(t["quote"])}</q> <span class="dim">@{H.escape(t.get("by", p["user"]))}, '
                f'{hx_day(p["at"][:10])}</span> <a class="x" href="{H.escape(url)}" target="_blank" rel="noopener">[x]</a>')
    def exhibit(e, cls=""):
        # A recovered image without a verified public post links to its own full-size file.
        url = posts[e["post"]]["url"] if e.get("post") else f'/img/hexicans/{e["file"]}'
        size = f' width="{int(e["display_width"])}"' if e.get("display_width") else ""
        return (f'<figure class="ex {cls}"><a href="{H.escape(url)}" target="_blank" rel="noopener"><img src="/img/hexicans/{H.escape(e["file"])}" '
                f'alt="{H.escape(e["alt"])}"{size} loading="lazy"></a><figcaption>{H.escape(e["cap"])}</figcaption></figure>')
    arts = []
    for i, b in enumerate(bets, 1):
        who = f'{H.escape(b["who"]["name"])} <a href="https://x.com/{H.escape(b["who"]["handle"])}" target="_blank" rel="noopener">@{H.escape(b["who"]["handle"])}</a>'
        stake = f'${b["stake"]:,}' + (f' + <span class="extra">{H.escape(b["stake_extra"])}</span>' if b.get("stake_extra") else "")
        paid = {True: '<span class="paid yes">PAID</span>', False: '<span class="paid no">NOT PAID</span>', "partial": '<span class="paid no">PARTLY</span>', None: '<span class="paid unknown">?</span>'}[b["paid"]]
        if b.get("paid_note"):
            paid += f' <span class="dim">{H.escape(b["paid_note"])}</span>'
        if b.get("paid_post"):
            paid += f' <a class="x" href="{H.escape(posts[b["paid_post"]]["url"])}" target="_blank" rel="noopener">[x]</a>'
        if b.get("avatar"):
            av = f"/img/hexicans/{b['avatar']}"
            who_row = (f'<div class="who-row"><span class="av" tabindex="0" aria-label="{H.escape(b["who"]["name"])}\'s profile picture">'
                       f'<canvas class="avc" data-src="{av}" data-mode="photo" aria-hidden="true"></canvas><img src="{av}" alt="" loading="lazy"></span><h3>{who}</h3></div>')
        else:
            who_row = f'<h3>{who}</h3>'
        exs = "".join(exhibit(e) for e in b.get("exhibits", []))
        after = sorted(b.get("after", []), key=lambda t: posts[t["post"]]["at"])
        after_row = (f'\n          <dt>paying up</dt><dd class="words">{"<br>".join(quote(t) for t in after)}</dd>' if after else "")
        story = b.get("side_story")
        story_row = ""
        if story:
            paragraphs = []
            for paragraph in story["paragraphs"]:
                links = " ".join(
                    f'<a class="x" href="{H.escape(posts[pid]["url"])}" target="_blank" rel="noopener">[x]</a>'
                    for pid in paragraph.get("posts", [])
                )
                paragraphs.append(f'<p>{H.escape(paragraph["text"])} {links}</p>')
            person = story.get("person")
            heading = ""
            if person:
                heading = (
                    f'<div class="guarantor-heading"><a href="https://x.com/{H.escape(person["handle"])}" target="_blank" rel="noopener">'
                    f'<img src="/img/hexicans/{H.escape(person["image"])}" width="112" height="112" alt="{H.escape(person["alt"])}" loading="lazy"></a>'
                    f'<div><h4>{H.escape(person["name"])}</h4><a href="https://x.com/{H.escape(person["handle"])}" target="_blank" rel="noopener">'
                    f'@{H.escape(person["handle"])}</a><div class="dim">Katie’s partner · the solvency reference</div></div></div>'
                )
            story_row = f'\n          <dt>{H.escape(story["label"])}</dt><dd class="side-story">{heading}{"".join(paragraphs)}</dd>'
        arts.append(f"""      <article class="box hbet {b["camp"]}" id="bet-{H.escape(b["id"])}">
        <span class="box-t">#{i} · <span class="tag">{"HEX" if b["camp"] == "hex" else "PulseChain"}</span></span><span class="box-t r">{stake}</span>
        {who_row}
        <dl class="kv">
          <dt>the bet</dt><dd>{"<br>".join(H.escape(x) for x in b["bet"])}</dd>
          <dt>their words</dt><dd class="words">{"<br>".join(quote(t) for t in sorted(b["terms"], key=lambda t: posts[t["post"]]["at"]))}</dd>
          <dt>what happened</dt><dd>{H.escape(b["result"])} <a class="x" href="{H.escape(b["check_url"])}" target="_blank" rel="noopener">[prices]</a></dd>{story_row}{after_row}
          <dt>paid</dt><dd>{paid}</dd>
        </dl>{exs}
      </article>""")
    people = len(bets)
    word = lambda n: ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"][n] if n <= 10 else str(n)
    lede = (f"Between 2022 and 2025, {word(people)} HEX and PulseChain holders made {word(n_bets)} bets with Eric, ${total:,} in all, that their coins "
            "would set new highs, go up tenfold or, in pDAI's case, reach a dollar. None came close, so by their own terms Eric won every one. "
            "That leaves the question in the title.")
    fill = {
        "/*STYLE*/": stylesheet(), "/*DESC*/": H.escape(lede), "/*LEDE*/": H.escape(lede),
        "/*SCORE*/": score,
        "/*CHART*/": chart, "/*CHARTALT*/": H.escape(chart_alt), "/*CHARTKEY*/": H.escape(key), "/*BETS*/": "\n".join(arts),
        "/*HEXLOGO*/": data_uri(BUILD / "assets" / "hex.png"), "/*PLSLOGO*/": data_uri(BUILD / "assets" / "pulsechain.png"),
    }
    html = tpl
    for ph, v in fill.items():
        assert html.count(ph) >= 1, f"hexicans placeholder {ph} missing"
        html = html.replace(ph, v)
    return html


def main(argv):
    items, ladder, bets = load()
    cubes, posts = load_cubes()
    out = {DEPLOY / "jamesob.html": build_exhibit(items, ladder), DEPLOY / "index.html": build_root(bets)}
    out.update(build_cube_pages(bets, cubes, posts))
    opens = load_open()
    out.update(build_open_pages(bets, cubes, opens, posts))
    incoming = load_incoming()
    out.update(build_incoming_pages(bets, cubes, incoming))
    out[DEPLOY / "hexicans.html"] = build_hexicans(posts)
    if "--check" in argv:
        stale = [p.name for p, s in out.items() if not p.exists() or p.read_text(encoding="utf-8") != s]
        if stale:
            sys.exit(f"stale: {', '.join(stale)} — run python3 -I build/assemble.py")
        print("deploy/ is up to date with data/")
        return
    for p, s in out.items():
        p.write_text(s, encoding="utf-8")
        print(f"wrote {p.relative_to(ROOT)} ({len(s):,} bytes)")
    print(f"{len(items)} items, {len(ladder)} ladder rows, {len(bets)} bets, {len(cubes)} cube pages, {len(opens)} open-bet pages, {len(incoming)} incoming-cube pages, {len(posts)} archived posts")


if __name__ == "__main__":
    main(sys.argv[1:])
