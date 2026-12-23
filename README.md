# tungsten.bet

Eric Wall bets a tungsten cube against people who are sure. The claim is public, the test for changing their mind is their own, the deadline is fixed, and the loser pays in metal.

- **tungsten.bet** — what this is, how it works, and the record.
- **tungsten.bet/adam, /keroles, /bitcoinerrrrr, /brad, /midas** — one page per cube won: the terms in both sides' words and the thread with times.
- **tungsten.bet/ziggamon** — a cube that is owed but has not arrived: the 2017 bet with Sergej Kotliar on whether a Bitcoin Cash upgrade would leave two coins, settled in April 2026, told from Eric's records with the chain's history from the Internet Archive.
- **tungsten.bet/jamesob** — the open bet with James O'Beirne (31 May 2025 → 31 May 2028): the AI results since the bet, rated step by step against the test James named, with the results from before the bet in a section of their own and a source and a caveat on every item.
- **tungsten.bet/secp256k1** — the open bet with Gwart (10 Dec 2026 → 10 Dec 2028) that 256-bit ECDSA keys are reduced to 90 bits of effective security or less: the thread, the two pages of terms Peter Rizun wrote for the same bet and where that stands, and the others who asked to join.

Corrections are welcome as pull requests. Read [CONTRIBUTING.md](CONTRIBUTING.md) first: primary sources only, caveats are append-only, nothing gets stronger than its source.

## Layout

```
data/items.json      the items on the James page (the source of truth; edit here)
data/ladder.json     the author's four ladder ratings per item
data/bets.json       the cubes won, the cubes owed and the open bets, on the front page
data/cubes.json      one page per cube won: terms and thread
data/open.json       one page per open bet that is a thread (secp256k1): terms, thread, a document posted beside it
data/incoming.json   one page per cube that is owed but has not arrived (ziggamon): terms and the story
data/posts.json      the text of every post the bet pages quote, as fetched from x.com
build/template.html  the James page template; build/root.html the front page template
build/cube.html      the cube page template; build/cube.js the ASCII cube every page draws
build/bet.html       the open-bet page template
build/assemble.py    builds deploy/ from data/ and build/
build/published/     (only when needed) a page published by hand ahead of its data, shipped as it is until that data changes; empty now
deploy/              what Vercel serves: index.html, jamesob.html, secp256k1.html, ziggamon.html, the five cube pages, img/, vercel.json
tests/               check_static.py (data, built pages, page rules); check_revision.py (PR rules)
SOURCES.md           the primary-source passages behind the corrections on the James page
```

## Build and check

```bash
python3 -I build/assemble.py && python3 -I tests/check_static.py
```

Every page is a single self-contained HTML file: inline CSS and JS, no framework, no build step beyond the splice above. The only external requests are Google Fonts.

## Deploy

`deploy/` is what Vercel serves. With the Vercel project connected to this repository, a push to `main` publishes it; the `vercel.json` at the root points a deploy of the whole repository at `deploy/`, so the project's root directory can be either. From the `deploy/` folder, `vercel --prod` still publishes by hand, but publish only what has been pushed: a deploy from `main` replaces the live site with what GitHub holds. Clean URLs are on, so `deploy/jamesob.html` is served at `/jamesob`.
