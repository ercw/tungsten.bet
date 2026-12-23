# Contributing

tungsten.bet is a record of bets and, for each open bet, a page of evidence against the other side's own test. The point of the pages is that a sceptic can trust them. Every change is judged against that.

## The rules

1. **Primary sources only.** A change to a number, a date, a label or a caveat cites the document itself: the paper, the journal's correction notice, the repository, the post, the thread. A press article, a summary or an audit by a model is a lead, not a source. Say what passage you relied on.
   *Changed by the maintainer on 30 November 2026:* a result does not have to be verified, refereed or even readable at its source to be listed. The page shows where things are heading, so a credible report of a capability is enough. What the rule now requires is honesty about the footing: label such an item `company-reported` or `preprint` as fits, give it a low confidence, and open its caveat with "Not verified here:" followed by what the entry rests on. Numbers, dates and quotations still come from the best source available, and corrections to existing items still cite the document itself.
2. **Caveats are append-only.** New facts are added to a caveat; nothing in it is removed or softened. If a caveat has become wrong, append the correction and say what changed and when. CI enforces this (`tests/check_revision.py`).
3. **Never make a claim stronger than its source.** If the paper says "estimated", the item says "estimated". A result that was challenged in print gets `contested: true` and the challenge in its caveat, with the challenge's citation.
4. **Labels have definitions.** `verification` is `peer-reviewed` (published in a reviewed venue), `preprint` (arXiv, ChemRxiv and the like, including a company's own preprint), or `company-reported` (a blog post, impact report or press release with no paper behind it). `llm` is true only when a language-model-class system did the proposing or coding. `physical` is true only when something ran on hardware, was synthesized, fabricated or deployed. `contested` is for a headline claim publicly challenged, not for ordinary disagreement.
5. **The ladder ratings are the author's.** `data/ladder.json` holds the four ratings per item (touched matter, AI necessary, huge leap, bears on qubits). A pull request may propose a change with its reasons; the maintainer decides, because the page says these are the author's reading.
6. **The verdict words on the James page are not computed.** They are the author's reading of where each of James's statements stands. Do not wire them to the data.

## Adding an item

Append to `data/items.json`. Ids are a letter and a number: `Q` quantum, `M` materials, `P` physics, `X` other. Fields:

| field | meaning |
|---|---|
| `date` | announcement or publication month, `YYYY-MM` |
| `title` | one line, the claim as the source states it |
| `domain` | `quantum`, `materials`, `plasma / fusion`, `atmospheric physics`, `fluids`, `theoretical physics`, `cryptography`, or a new one if needed |
| `tier` | 1 LLM-driven system produced a physical artifact; 2 non-LLM AI, physical and deployed; 3 LLM output, theory or simulation only |
| `llm`, `physical`, `quantum` | booleans as defined above; `quantum` means the result is about quantum computing or quantum physics |
| `verification` | see rule 4 |
| `contested` | `true` only when it applies; otherwise leave the field out |
| `who` | who did it and where it appeared |
| `what` | what was shown, with the numbers the source gives |
| `artifact` | what physical thing, if any, came out of it |
| `caveat` | what a sceptic should know; never empty |
| `P`, `H`, `W`, `C` | the score: physicality 0–10, horizon (`now`, `years`, `decades`, `someday`), weight 1–4, confidence 0–1; the scale is in the James page's footer |
| `url` | the primary source |

Then add the item's row to `data/ladder.json` (`matter`, `necessary` true/false/`"arguable"`, `leap` `none`/`early sign`/`leap`, `qubits`, and a one-line `why`), rebuild, and run the checks.

## Correcting the bet record

`data/bets.json` holds the front page's record: the cubes Eric has announced winning (`won`, numbered in the order he announced them) and the bets still open (`open`, each with the page that covers it). Every row quotes Eric's own post (`claim`, `claim_url`). Each won row follows the post from the day the cube arrived. A lost bet goes in as `lost`, and the front page's "Never lost" section then has to change.

`data/cubes.json` holds one page per won cube. Every quote on those pages points at a post in `data/posts.json`, which keeps the post's text as fetched from x.com (the @-names at the start of a reply removed, nothing else changed). `tests/check_static.py` fails if a quote or excerpt is not word for word in its post, so to quote a new post, fetch it and add it to `posts.json` first. `[…]` in an excerpt marks a cut.

`data/open.json` holds one page per open bet that is a thread rather than a dataset. Its rows quote posts under the same rule. An open bet in `bets.json` also carries `opened`, `settles` and a `blurb`, the paragraph under its link on the front page. Each page gives the date of its record (`as_of`), because an open bet keeps moving: when the thread moves, fetch the new posts, add them, and move the date.

Such a page keeps two things apart. A bet is on when Eric has said so in public, and the page names that person and nobody else. Terms someone proposed are that person's terms until both sides accept them, and the page says which points are still open.

A bet that is settled while its cube has not arrived goes in as `incoming`, with `opened`, `settled` (the month) and a `blurb`, and its page in `data/incoming.json`. Such a bet may have no public thread: the one there now was made in a private Slack. Its page quotes no private message. It gives the terms and the story in the page's own words, says they are from Eric's records, and links every date in the story to a public source. The pictures it shows go in `deploy/img/<route>/`. When the cube arrives and Eric announces it, the bet becomes `won` with the next number, quoting that post like every other row, and gets a page in `cubes.json`.

A document posted as pictures goes into `posts.json` as `image_text`, typed out exactly, with exponents written `2^90`. The page sets it as text from `open.json`, and the checks fail if the two differ. The pictures themselves go in `deploy/img/<route>/`.

## Build and check

```bash
python3 -I build/assemble.py
```

```bash
python3 -I tests/check_static.py
```

Edit `data/` and `build/`, never `deploy/` by hand; `deploy/` is what the build writes and what Vercel serves. CI runs the same checks on every pull request, plus the revision rules against the base branch.
