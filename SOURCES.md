# Source checks for tungsten.bet/jamesob

Twelve facts about the AI results on the James page were checked against primary sources on 18 October 2026. Each passage below is copied from the source; the item ids (M1, Q3, P9 …) are the ids in `data/items.json`.

**Method.** Each source was opened and the passage copied verbatim. Where a publisher page could not be opened, bibliographic facts come from publisher-deposited metadata (Crossref) and from OpenAlex, Semantic Scholar and the arXiv API. Figures in images were not read; only text.

**Could not open.** `pubs.rsc.org` (Materials Horizons, check 3) and `pubs.acs.org` (JACS, check 2) refused automated access. For those two the bibliographic facts come from Crossref and OpenAlex, the abstracts from ChemRxiv (the paper's own preprint) and from the arXiv API's DOI field; what each record did and did not show is stated under the check. The GNoME paper's DOI is `10.1038/s41586-023-06735-9`; the `-z` form does not resolve.

Verdicts: **VERIFIED**, **PARTLY VERIFIED** (which part, and why the rest is not), **NOT VERIFIED**, **COULD NOT OPEN**.

---

## 1. M1 (GNoME / A-Lab). Author correction 36 of 57; "novel" meant new to the platform; 736 are retrospective matches

**VERIFIED** (all three parts).

- Author Correction, Nature 650, E1, published 19 January 2026: https://www.nature.com/articles/s41586-025-09992-y (Crossref: `update-to` 10.1038/s41586-023-06734-w, type "correction"). Text: "We acknowledge that the original claims of material novelty were subject to misinterpretation—their intention was to indicate that the materials were new to the prediction platform, not necessarily new to science." and "we have manually re-analyzed the diffraction patterns and have confirmed that the prediction platform came to the correct conclusion in 36 of its 40 reported successes, with 4 compounds being inconclusive. This re-analysis was peer-reviewed post-publication. The total number of compounds successfully made by the platform has now been updated to exclude four target materials whose presence is inconclusive from XRD alone. We have also removed one compound from the discussion (Zn2Cr3FeO8) that was mistakenly included in the training data."
- The corrected A-Lab article, https://www.nature.com/articles/s41586-023-06734-w (banner "An Author Correction to this article was published on 19 January 2026. This article has been updated"): abstract now reads "Over 17 days of continuous operation, the A-Lab realized 36 compounds from a set of 57 targets"; body: "the A-Lab synthesized 36 of the 57 target compounds over 17 days of continuous experimentation, representing a 63% success rate."
- GNoME paper, https://www.nature.com/articles/s41586-023-06735-9 (Methods, "Validation through experimental matching and r2SCAN"): "All candidates for GNoME are derived from snapshots of databases made in March 2021 … Concurrent to our discovery efforts, researchers have continued to experimentally create new crystals, providing a way to validate GNoME findings. Of the experimental structures aggregated in the ICSD, 736 match structures that were independently obtained through GNoME." and "Overall, we found 736 matches, providing experimental confirmation for the GNoME structures. 184 of these structures correspond to novel discoveries since the start of the project." The 736 are database matches made by the authors, not syntheses of GNoME predictions by others. (The DeepMind blog the item linked says "External researchers in labs around the world have independently created 736 of these new structures experimentally", which is the stronger reading.)

**On the page:** title and `what` numbers (36 of 57, with the original 41 of 58 kept in brackets; 736 described as matches), caveat appended with the correction, URL swapped from the DeepMind blog to the GNoME paper. `contested` already true.

## 2. M2 (Microsoft/PNNL electrolyte). Published in JACS 146(29):20009, 9 July 2024

**VERIFIED** (bibliographically; the ACS page itself COULD NOT OPEN, HTTP 403).

- Crossref record for 10.1021/jacs.4c03849: title "Accelerating Computational Materials Discovery with Machine Learning and Cloud High-Performance Computing: from Large-Scale Screening to Experimental Validation", *Journal of the American Chemical Society* 146(29), 20009–20018, published online 9 July 2024, print 24 July 2024; authors Chen, Nguyen, Lee, Baker, Karakoti, Lauw, Owen, Mueller, Bilodeau, Murugesan, Troyer.
- arXiv API for the preprint 2401.04070 (submitted 8 Jan 2024): DOI field `10.1021/jacs.4c03849`; abstract: "navigate through more than 32 million candidates and predict around half a million potentially stable materials … our discovery pipeline further identified 18 promising candidates with new compositions … We then synthesized and experimentally characterized the s[tructures]". This is the work the item describes (32 million to 18, synthesized).
- PNNL publication record (search result): same citation, dated August 2024.

**On the page:** `verification` company-reported → peer-reviewed; `who` and caveat note the JACS citation; URL swapped to the ACS DOI. Date left at 2024-01 (dates on the page are the month of announcement).

## 3. M3 (MatterGen). 169 GPa inferred from Young's modulus and a computed Poisson ratio, maximum of four (158 ± 11); Materials Horizons 2026 says the product is a known 1970s Ta–Cr oxide

**VERIFIED** for the measurement; **VERIFIED** that the Materials Horizons paper exists and makes the claim; the year is 1971 in the journal abstract and 1972 in the preprint abstract; the RSC page **COULD NOT OPEN**.

- Nature 639, 624 (2025), https://www.nature.com/articles/s41586-025-08628-5: "This structure was generated by targeting a bulk modulus value of 200 GPa; we predict a value of 222 GPa using DFT for the ordered TaCr2O6 structure generated by MatterGen and similar bulk modulus values (219 GPa) for two other ordered approximations corresponding to the same disordered structure (Fig. 6c). We also experimentally measure the Young's modulus of the sample by nanoindentation and estimate its bulk modulus using the DFT-computed Poisson ratio of 0.30. The estimated bulk modulus is up to 169 GPa after four measurements (158 ± 11 GPa), in which the maximum of the four measurements is our best estimate given that the experimental powder sample is likely non-compact." Fig. 6c caption: "Two views of the disordered TaCr2O6 structure we experimentally synthesize."
- Materials Horizons paper: Crossref 10.1039/d6mh00268d, "Continued challenges in high-throughput materials predictions: MatterGen predicts compounds from the training dataset", Mikkel Juelsholt, *Materials Horizons* 13(11), 5672–5679 (2026), record created 20 April 2026, with `has-preprint` ChemRxiv 10.26434/chemrxiv-2025-mkls8 (v1 19 June 2025, v3 23 Jan 2026). ChemRxiv v3 abstract: "MatterGen was used to predict the novel compound TaCr2O6, which was subsequently synthesised in a disordered form as Ta1/3Cr2/3O2. However, detailed crystallographic analysis, presented in this paper, reveals that this is not a novel compound but is identical to the already known compound Ta1/2Cr1/2O2 reported in 1972 and actually included in MatterGen's training dataset." Semantic Scholar's copy of the journal abstract reads "identical to the previously reported Ta1/2Cr1/2O2, first described in 1971 and included in MatterGen's training dataset." The journal page (https://pubs.rsc.org/en/content/articlelanding/2026/mh/d6mh00268d) could not be opened to settle the year.

**On the page:** `contested: true`; `what` now says how 169 GPa was obtained; caveat appended with the inference and the Juelsholt challenge (both years given).

## 4. Q3 (AlphaEvolve on Willow). The report links arXiv 2510.19550; "10× lower error" is approximation error under a gate budget, 10.4% → 0.82%; first submitted Oct 2025

**VERIFIED.**

- https://deepmind.google/blog/alphaevolve-impact/ (dated May 7, 2026): "suggesting quantum circuits with 10x lower error" with that phrase hyperlinked to https://arxiv.org/abs/2510.19550, the only arXiv link in the passage.
- arXiv 2510.19550, "Quantum computation of molecular geometry via many-body nuclear spin echoes", 323 authors, v1 22 Oct 2025, no later version. Abstract: "we simulate the molecular OTOCs on a Willow superconducting quantum processor, using AlphaEvolve-optimized quantum circuits and arbitrary-angle fermionic simulation gates." Methods: "AlphaEvolve is used to generate a set of Python functions that produce quantum circuits approximating Hamiltonian evolution … [starting from] a human-written program (a first-order Trotter formula) … AlphaEvolve ultimately generated a population of programs that produce simulation circuits with significantly lower approximation error against the reference (improving from a 10.4% mean error to 0.82%), while remaining below the gate budget enforced by the device". Outlook: "our AlphaEvolve optimization loop relies on evaluating candidate circuits against a complete, classically pre-computed dataset of OTOCs, which is not immediately scalable to beyond-classical system sizes."

**On the page:** `verification` company-reported → preprint (the figure now has a primary source); `what` states the 10.4% → 0.82% approximation error; `who` and caveat name the preprint and its date; URL swapped to the arXiv abstract. Date left at 2026-05 (the impact report is still the item's announcement); the preprint's October 2025 date is in the caveat.

## 5. Q1 (AlphaQubit). Distance 5: 2.748% vs 2.915% (tensor network) vs 3.597% (correlated matching), so ~6% and ~24%, not 30%

**PARTLY VERIFIED.** The 2.748% and 2.915% figures and the ~6% are in the paper's text. The 3.597% correlated-matching figure is **NOT VERIFIED**: it does not appear in the paper's text, the Fig. 3 caption, or the text layer of the Supplementary Information PDF; it would be a value read off Fig. 3b. The 30% is Google's blog figure, which the paper's text never states.

- Nature 635, 834 (2024), https://www.nature.com/articles/s41586-024-08148-8: "AlphaQubit achieves an LER of (2.901 ± 0.023) × 10−2 at distance 3 and (2.748 ± 0.015) × 10−2 at distance 5 (Fig. 3a,b) … This LER is even lower than that of the tensor-network decoder—(3.028 ± 0.023) × 10−2 at distance 3, (2.915 ± 0.016) × 10−2 at distance 5 … State-of-the-art MWPM-based decoders, such as correlated matching (MWPM-Corr), matching with belief propagation (MWPM-BP) and PyMatching … lead to higher LERs than the tensor network and AlphaQubit (Fig. 3a,b)." (2.915 − 2.748)/2.915 = 5.7%.
- Google blog, 20 Nov 2024, https://blog.google/innovation-and-ai/models-and-research/google-deepmind/alphaqubit-quantum-error-correction/: "In the largest Sycamore experiments, AlphaQubit makes 6% fewer errors than tensor network methods" and "AlphaQubit also makes 30% fewer errors than correlated matching, an accurate decoder that is fast enough to scale." No distance is named for the 30%.
- Supplementary Information PDF (41586_2024_8148_MOESM1_ESM.pdf): text layer contains no "3.597", "MWPM-Corr" or "Sycamore".

**On the page:** caveat appended (the 6% is the paper's distance-5 result; the 30% is the blog's figure, not in the paper's text); URL swapped to the Nature paper. The 30% is left in `what` because no primary text gives a replacement number.

## 6. Q2 (AlphaQubit 2). Sub-1 µs is per-cycle throughput, latency < 500 µs; distance-27 colour code does not match the extrapolated trend

**VERIFIED.**

- arXiv 2512.07737 (v1 8 Dec 2025, v2 11 Mar 2026), https://arxiv.org/html/2512.07737v1 and v2. Section 4: "Both AQ2 and AQ2-RT are streaming decoders … whose throughputs can be maintained for longer experiments without any increase in latency, which remains below 500 μs"; "AQ2-RT achieves this stringent real-time throughput for the surface code up to distance 11"; "We have not yet addressed reducing the latency between the final measurement and the decoding result". Fig. 4a: "Logical error per cycle vs. throughput (average time per cycle)". Section 3.3: "AQ2 achieves near-optimal accuracy on the surface code up to code distance 23" and, for the colour code, "At distance 27, an ensemble of 3 models reaches a logical error per cycle of 8.0×10−11 … but does not match the idealized trend in this regime where training AQ2 is more difficult and expensive"; Section 6: "we observed a deviation from ideal scaling at the highest distances, particularly for the colour code at distance 27". The "idealized trend" is Tesseract extrapolated linearly from distances 5 and 7.

**On the page:** `what` corrected (near-optimal to 23; colour code to 27 below the idealized trend; per-cycle figure labelled throughput with latency below 500 µs); caveat appended.

## 7. Q5 (meta-design). 133M-parameter task-trained transformer; journal date 19 Feb 2026, not April

**VERIFIED.**

- Nature Machine Intelligence 8, 148–157 (2026), https://www.nature.com/articles/s42256-025-01153-0: "Received 10 December 2024, Accepted 05 November 2025, Published 19 February 2026, Version of record 19 February 2026, Issue date February 2026" (Crossref agrees: published 2026-02-19). Methods: "The model has approximately 133 million parameters and is trained from random initialization for 750,000 steps with a batch size of 256 (approximately 2.5 epochs on a dataset of 56 million samples)." Same sentence in the arXiv version 2406.02470 (v1 4 Jun 2024).

**On the page:** `date` 2026-04 → 2026-02; caveat appended (133M parameters, trained from scratch, journal date); `who` notes the date; URL swapped from Physics World to the journal article.

## 8. M5 (Lila). The preprint is arXiv 2609.30133 and it gives benchmark numbers

**VERIFIED** that it is the paper and that it gives in-house benchmark numbers; the current caveat's "no benchmark numbers given" is wrong as written.

- arXiv 2609.30133, "AI-guided high-throughput discovery of iridium- and ruthenium-free palladium-oxide catalysts for durable acidic oxygen evolution", v1 24 Sep 2026, v2 25 Sep 2026; PDF front matter: all 22 authors "Lila Sciences, Inc., Cambridge, MA"; "This research was funded entirely by Lila Sciences, Inc." Abstract: "an artificial intelligence (AI)-guided, human-supervised closed-loop platform (>90% automation) … 2,942 catalysts across 53 material systems and 26 elements … PdOx at ~200 h and NiTaPdOx at ~470 h. InMnPdOx … below 0.5 V over 1,000 h". Section 3.3: "we benchmarked the two leads (InMnPdOx and NiTaPdOx) against RuOx and PdOx films made on the same platform … InMnPdOx held a stable overpotential of 0.45 V (not iR-corrected), within 40 mV of RuOx (0.41 V) and roughly 90 mV below the best non-PGM catalyst." Workflow: "human operators perform sample-fixture transfers and initiate instruments, while experimental runs, data ingestion, model training, ranking, candidate generation, and closed-loop feedback are automated." No comparison to literature RuO2/IrO2 values; "comparable to ruthenium" is the item's paraphrase of the in-house RuOx comparison.

**On the page:** caveat appended with the numbers and their in-house nature (the original wording kept); `who` carries the arXiv number; URL swapped from unite.ai to the arXiv abstract.

## 9. M6, a new item: Jeon et al., Advanced Materials, 10 Aug 2026, doi 10.1002/adma.74502

**VERIFIED.** Real, open access, peer-reviewed, LLM-generated recipes, three unreported compounds made, humans ran the experiments.

- https://advanced.onlinelibrary.wiley.com/doi/10.1002/adma.74502 (Crossref agrees): "Closed-Loop Solid-State Synthesis Planning for Materials Discovery With Large Language Models", Dong Won Jeon, Dong Hwi Kim, Taeyang Jeon, Joo Yeong Na, Heegyu Kim, Hyunsouk Cho, Dae Soo Jung, Ju Li, Jin-Sung Park, Sung Beom Cho; *Advanced Materials* 38(58), e74502; "First published: 10 August 2026"; "Open Access"; affiliations Sungkyunkwan University, Ajou University, KICET, MIT (Ju Li, corresponding).
- Abstract: "Using a retrieval-augmented generation (RAG) approach, the system first retrieves similar recipes from the corpus and then generates a new candidate recipe conditioned on those exemplars … the framework was applied to unreported solid-state electrolyte candidates identified through first-principles screening, and multiple oxy-selenide compounds were successfully synthesized through iterative feedback between the model and experiment."
- Results: "we generated 660 hypothetical structures … Structures absent from the MP database were regarded as unreported candidates. These hypothetical structures were then subjected to first-principles calculations"; "we performed the synthesis at 600°C for 3 h … secondary phases … the sample synthesized at 400°C exhibited a single-phase LiCr(SeO3)2 without any detectable secondary phases"; "Through this iterative verification workflow, we successfully synthesized LiCr(SeO3)2 … Following the same procedure, we confirmed suitable synthesis conditions for LiAl(SeO3)2 and CsLiSeO4 through three consecutive experiments guided by the recipe generator"; for the known LiGa(SeO3)2, "we successfully synthesized the target compound using an alternative SSR route after three iterative feedback cycles". Methods: "The mixture was thoroughly ground in an agate mortar for 15 min in ambient air … transferred into alumina crucibles and placed in a tube furnace." Introduction: "successfully synthesized them with fewer attempts by combining the recipe generator developed in this study with domain expert feedback." The recipe generator's base model is not named in the main text (GPT-4o is named only as the scoring model and GPT-4o-mini inside a third-party synthesizability checker).

**On the page:** added as item M6 (tier 1, llm true, physical true, quantum false, peer-reviewed, 2026-08, P 6, H years, W 1.5, C 0.9) with a caveat that humans chose the targets and ran the experiments; LADDER entry matter true, necessary "arguable", leap "early sign", qubits false. The C of 0.9 rather than the page's usual 1.0 for peer-reviewed work: one paper from one group, two months old, no independent replication.

## 10. P7 (nine loops). 107,053 coefficients are at symbol level; ~$100 CPU but $1,000–2,000 per approach with model use

**VERIFIED.**

- https://smsharma.io/cosmic-nine-loops/ ("Cosmically Normalized Six-Point Amplitudes at Nine Loops", 16 September 2026): "The nine-loop symbol in quintuple-coproduct form below was computed by Claude (Anthropic)"; "Its exact coefficients come from a separate direct bootstrap of the nine-loop symbol in the space of hexagon functions … The septuple file and the quintuple representation agree on every coefficient compared: all 107,053 nonzero coefficients that determine the septuple file, 3,401 of them modulo the two primes only." Of the function-level file: "The function was obtained separately; it has been computed once, and there is no second, independent computation of it." No costs on the page.
- https://www.anthropic.com/research/yes-claude-can-do-nine-loops ("Yes, Claude can do Nine Loops", Sep 25, 2026, guest post by Matt von Hippel with an addendum by Lance Dixon): "Claude ended up doing the calculation two different ways: the original bootstrap, and the indirect form-factor approach. Either approach would have cost an end-user around one or two thousand dollars, mostly due to the expense of running Claude for so long. The bootstrap calculation, done with the Python programming language with package SymPy, took around $100 of the budget, corresponding to running 96 CPUs for a week."

**On the page:** `what` now says the agreement is at symbol level, that the beyond-symbol completion was computed once, and gives both cost figures; URL swapped from unite.ai to the Anthropic post.

## 11. P8 (Navier–Stokes). Hales on Tao's blog (9 Oct 2026): formalisation confirmed by more than a dozen proof checkers; Bastounis–Circelli–Hansen do not claim the formal theorem is false

**VERIFIED.**

- https://terrytao.wordpress.com/2026/10/09/what-mathematicians-should-know-about-the-lean-theorem-proverquestions-of-reliability-and-ai/ : "This is a guest post by Thomas Hales." Dated 9 October 2026. "The Navier-Stokes formalization has already been confirmed by more than a dozen proof-checkers."
- arXiv 2610.08144 (v1 6 Oct 2026), "Navier-Stokes lost in translation: Why Lean verification of AI autoformalisation does not guarantee correct natural language proofs", Bastounis, Circelli, Hansen. Abstract: "we show that the formalised Lean proof does not correspond to the NL proof of blow-up of solutions to the Navier-Stokes equations." No sentence claims the Lean theorem or the paper's theorem is false; the item's existing caveat already said so.

**On the page:** caveat appended with the Hales sentence. `contested` stays true (the prose-vs-Lean mismatch is unresolved).

## 12. P9 (372 families). 372 families and 719 (or 722) manuscripts; "70 physics families" needs a selection list; "no human has read most of them" needs a source

**VERIFIED** on all three points: the counts, a selection list that gives exactly 70, and the absence of any repository statement behind "no human has read most of them".

- https://github.com/openai/math README: "The current catalogue contains 719 manuscripts organized into 372 families … Each family is classified by mathematical discipline." and "The repository has ~42% top-line results formalized." Commit history: initial commit 6 Oct 2026; the 8 Oct merge "Update manuscripts and Lean formalizations" changed README and CONTENTS from "722 manuscripts" to "719". `history.md` ("October 7, 2026"): "we have withdrawn the following three manuscripts … This brings the total percentage of top-line results formalized to 300 / 719 = ~42%."
- `overview.pdf` ("OpenAI Research Catalog, 372 result families in 719 manuscripts, October 6, 2026") groups the families into 17 subject sections. Counting entries per section: Mathematical physics 25 (families 260–284, which include the quantum-information results: Moore's parity conjecture for QAC0, QMA-hardness, entangled-game repetition, channel capacities), Partial differential equations 16 (362–377, including "Universal computation in forced Navier–Stokes flows" and "De Giorgi's conjecture in dimension eight"), Probability and statistical mechanics 29 (211–239). 25 + 16 + 29 = 70. That is the only combination of whole sections that gives 70, so it is the selection the item's title rests on.
- On human reading: the README says the results "were obtained with the same procedure using an unreleased internal OpenAI model", that "Some of the unformalized results could have issues", and that "the writeup for the Re(s) > 11/12 zero-free region for the Riemann zeta function was human edited for readability." Nothing in README, CONTENTS, history or the overview says who has or has not read the manuscripts.

**On the page:** `what` gives 300 of 719 and 722 → 719; caveat appended with the selection list and a note that "no human has yet read most of them" is the author's inference (the original wording kept).

---

## What changed in `data/items.json`

| Item | Fields changed | Source |
|---|---|---|
| M1 | title, what, caveat (appended), url | Nature 650 E1; Nature 624 86 (corrected); Nature 624 80 |
| M2 | verification → peer-reviewed, who, caveat (appended), url | Crossref 10.1021/jacs.4c03849; arXiv 2401.04070 |
| M3 | contested → true, what, caveat (appended) | Nature 639 624; Crossref 10.1039/d6mh00268d; ChemRxiv 2025-mkls8 v3 |
| Q1 | caveat (appended), url | Nature 635 834; Google blog 20 Nov 2024 |
| Q2 | what, caveat (appended) | arXiv 2512.07737 v1/v2 |
| Q3 | verification → preprint, who, what, caveat (appended), url | deepmind.google/blog/alphaevolve-impact; arXiv 2510.19550 |
| Q5 | date → 2026-02, who, caveat (appended), url | Nat. Mach. Intell. 8 148; arXiv 2406.02470 |
| M5 | who, caveat (appended), url | arXiv 2609.30133 |
| P7 | what, url | smsharma.io/cosmic-nine-loops; anthropic.com post of 25 Sep 2026 |
| P8 | caveat (appended) | Tao's blog 9 Oct 2026; arXiv 2610.08144 |
| P9 | what, caveat (appended) | github.com/openai/math README, history.md, overview.pdf |
| M6 | new item | Adv. Mater. 38 e74502 |

Not changed anywhere: `domain`, `tier`, `llm`, `physical`, `quantum`, `artifact`, `P`, `H`, `W`, `C` of the 22 original items; no caveat text removed (the test now enforces this). `data/ladder.json` gained an M6 row; no existing row changed.

---

# Checks of 27 October 2026

Three changes to the James page were checked on 27 October 2026, the same way as above. The session that wrote them could open `anthropic.com` and `github.com` (pages and raw files) but not `arxiv.org`, `openai.com`, `deepmind.google`, `quantinuum.com` or `claymath.org`; what each check could and could not see is stated under it.

## 13. Q8, a new item: Anthropic, "Designing more efficient quantum circuits with Claude", 16 October 2026

**VERIFIED** against the post; the paper it links (arXiv 2610.22367) **COULD NOT OPEN**, so the item's figures are the post's.

- https://www.anthropic.com/research/designing-efficient-quantum-circuits (Oct 16, 2026; Science): "Claude found designs that improve on the best published circuits, in some cases by an order of magnitude or more." "Across eight computational primitives", spanning chemistry, optimization, quantum simulation, number theory and numerical computing. "Claude Mythos 5 could successfully work in a closed loop" … "with no human input between rounds"; the score is "the number of qubits used, multiplied by the number of gates". Point addition: "Compared with the smallest previous design, one circuit in the family uses 12% more qubits but 17x fewer gates." and "After working for 53 hours with minimal human input". DQI decoder: "reduced the number of gates in the decoder by a factor of 12" and "ran 403 million sample decodings to measure how often these exceptions actually occurred". Storage: "would take 665 qubits" against "sets aside room for just one saved value, or 19 qubits" and "About one run in 10,000 needs more than that and fails". Lean: "it prompted Claude to write Lean proofs to verify its divsteps design". Limits: "Circuit design is only one part of building a useful quantum computer." and "useful quantum computing could arrive sooner". The post does not say any circuit ran on quantum hardware. Named: Andi Gu (lead, Anthropic STEM Fellows Program), Alek Kemeny (Anthropic), Susanne Yelin (Harvard), Mikhail Lukin (Harvard, QuEra). "Read the full paper on arXiv": https://arxiv.org/abs/2610.22367.
- The FeMoco figures on the page (about 50 trillion Toffoli gates in 2017 down to about 340 million) are the field's published estimates, cited for context, not Claude's result; they are left out of the item.

**On the page:** added as item Q8 (tier 3, llm true, physical false, quantum true, preprint, 2026-10, P 6, H years, W 1.5, C 0.8); LADDER row matter false, necessary true, leap none, qubits true.

## 14. P9 (372 families). The repository's 26 October update: 721 manuscripts in 373 families, two additions with Lean

**VERIFIED** (raw `README.md`, `history.md` and `CONTENTS.md` of github.com/openai/math, main branch, fetched 27 October 2026).

- README: "The current catalogue contains 721 manuscripts organized into 373 families." and "The repository has ~42% top-line results formalized."
- history.md, "October 26, 2026": "We have added two new manuscripts with accompanying Lean formalizations: *Local smoothing for the Euclidean wave equation.* The proof uses an auxiliary partial differential equation to establish Sogge's local smoothing for waves in every spatial dimension at least two. It also yields the Kakeya maximal and dimension conjectures and Stein's spherical restriction estimates throughout the interior of the conjectured range. We are releasing the model output directly, as we did in our October 6 release. *The Exponential Time Hypothesis is False.* The paper gives a deterministic algorithm that exactly counts satisfying assignments of fixed-width CNF formulas in subexponential time and polynomial space. The case of 3-SAT refutes the Exponential Time Hypothesis. An independent working group of computer scientists led by Russell Impagliazzo, Ramamohan Paturi, and Ryan Williams will examine and explain the proof. At the group's request, we are making the materials public immediately so others can examine them as well." The same entry adds a Lean formalization for "The rational Hodge conjecture for CM abelian varieties".
- CONTENTS.md: family 079 "Local smoothing for the Euclidean wave equation" (manuscript dated October 25, 2026, with Lean) and family 378 "Disproof of the Exponential Time Hypothesis" (with Lean).
- Neither file mentions the physics result announced the same day (check 15).

**On the page:** `what` and caveat appended; title, labels and ratings unchanged.

## 15. P10, a new item: OpenAI's physics claim of 26 October 2026

**COULD NOT OPEN.** `openai.com` was refused from the session that wrote this entry, so the post itself was not read. The item rests on the search engine's rendering of the post, which two separate queries returned in the same words, and on coverage; it is labelled company-reported and rated C 0.3. Before this entry is deployed, open https://openai.com/index/building-scientific-understanding-with-academic-communities/ and confirm the three points below, then record what the post says here.

- As returned by the search engine (its rendering of the post, not necessarily verbatim): the announcement gives a mathematically rigorous existence proof of certain interacting quantum field theories containing gauge fields and fermions in four dimensions, including Quantum Chromodynamics (QCD) and a unified completion of the Standard Model, and builds on Balaban's approach in constructive quantum field theory; a group led by David Gross, with Michael Douglas, Arthur Jaffe, Igor Klebanov and Nikita Nekrasov, will shepherd the effort and initially hold the AI artifacts while preparing its own writeup. To confirm against the post: (1) the exact wording of the claim; (2) the review group's members and that the artifacts are held; (3) whether the post names the model or gives dates.
- Coverage (leads, not sources): The Asia Business Daily, 27 Oct 2026, says the model produced the Yang–Mills proof on 9 September and a QCD-related proof on 18 September and that the Yang–Mills formalisation was completed on 16 October; OfficeChai says the pure Yang–Mills result does not address the mass gap. The dates and the mass-gap point are in the caveat as "coverage says".
- The repository's 26 October entry (check 14) does not mention the physics result; nothing about it is public.

**On the page:** added as item P10 (tier 3, llm true, physical false, quantum false, company-reported, 2026-10, P 2, H someday, W 2, C 0.3); LADDER row matter false, necessary true, leap none, qubits false.

---

## What changed in `data/items.json` on 27 October 2026

| Item | Fields changed | Source |
|---|---|---|
| Q8 | new item | anthropic.com post of 16 Oct 2026 (paper arXiv 2610.22367, not opened) |
| P9 | what, caveat (appended) | github.com/openai/math README, history.md, CONTENTS.md |
| P10 | new item | openai.com post of 26 Oct 2026 (not opened; see check 15) |

No caveat text removed; no label, flag or rating of an existing item changed. `data/ladder.json` gained Q8 and P10 rows; no existing row changed.

---

# Checks of 17 November 2026

Eight changes to the James page were checked on 17 November 2026, the same way as above. Open from the session that wrote them: `arxiv.org` (abstract records and full-text HTML), `api.crossref.org`, `github.com` raw files, `anthropic.com`, `nvidianews.nvidia.com`, `quantinuum.com`, `claymath.org`. Refused to automated clients (HTTP 403): `openai.com`, `journals.aps.org`, `pppl.gov`, `science.org`; for those, what was and was not seen is stated under each check. Quotations from arXiv are from the full-text HTML of the version named.

## 16. P10 (OpenAI, Yang–Mills). The Lean proof of the pure Yang–Mills part is public and assessed; the assessment's own limits

**VERIFIED** against the reviewing group's repository. OpenAI's post of 26 October still **COULD NOT OPEN** (403), so check 15's three points about that post stand unconfirmed; this check replaces the post as the item's source.

- https://github.com/yang-mills-group/YM, README: "The first package concerns **OpenAI's submission of 28 October 2026**. The assessment is dated **10 November 2026**. In our opinion, this submission proves that a relativistic quantum field theory satisfying the Wightman axioms can be constructed as a scaling limit of four-dimensional Wilson lattice gauge theory for any simple compact gauge group. It does not prove that the infinite-volume limit is unique or that there is a mass gap." Its table of submissions lists "OpenAI, 4 November 2026 | work in progress" and "Alpöge and Sussman, 15 November 2026 | work in progress". On other theories: "Proposals concerning QCD or chiral SU(5) should identify that category so they can be considered for the corresponding results repository."
- `docs/assessment-1.pdf` in that repository ("Validation of the OpenAI Yang–Mills construction. Based on Lean code submitted October 28, 2026 … Yang–Mills group Nov 10, 2026 release"): "OpenAI's construction does not certify the full Jaffe–Witten problem: no mass gap is claimed. Uniqueness across volume subsequences and agreement of the component theories are also unresolved." "Validation. A clean rebuild, axiom audit, and Comparator check passed. Our additional Lean checks establish that the submitted construction satisfies the independently formulated requirements described below, using the submission's proved results." "Sources and attribution. This assessment uses the Lean sources submitted by OpenAI on Oct 28, 2026 and available in the repository yang-mills-group/OpenAI-YM-20261028. It does not draw on the separate informal proof manuscript. We used OpenAI's Astra to assist with the digestion of the supplied Lean code. We do not claim to fully understand the proof yet." "Our group's only connection to OpenAI (besides accepting their submissions) is the use of their Astra model to help with analysis. Our group has no present connection to the Clay Mathematics Institute." Acknowledgements: "This document was prepared by Michael R. Douglas, Arthur Jaffe, Ron Nissim and Fred Rajasekaran, with contributions from other group members and consultants, and approved by the entire group."
- https://github.com/yang-mills-group/OpenAI-YM-20261028, README: "A positive mass gap, general exclusion of continuous-mass generalized free fields and all-orders MS-bar matching are outside its scope."
- Not in these documents: the name David Gross (the group's leadership is from OpenAI's announcement as returned by search, and from coverage), any statement about QCD's proof, and the length or release status of the written manuscript (coverage says 1,147 pages, unreleased).
- https://www.claymath.org/ (front page, 17 Nov 2026): the latest news item is still "11 September 2026 Navier-Stokes Announcement"; nothing on Yang–Mills.

**On the page:** title, `who`, `what` and `url` rewritten to the assessment; `verification` company-reported → preprint (public Lean sources in a repository, as Q7 and P9); C 0.3 → 0.8 (an outside group's assessment, with its stated limits); W 2 → 3 (the assessment judges that it constructs a four-dimensional Wightman theory, short of the Clay problem); caveat appended, the 27 October wording kept. LADDER `why` updated; ratings unchanged.

## 17. Q8 (Claude circuits). The paper behind the post

**VERIFIED.** The paper could not be opened on 27 October; it could on 17 November.

- arXiv 2610.22367 v1, "Discovering state-of-the-art quantum circuits with large language models", Andi Gu, Alek H. Kemeny, Susanne F. Yelin, Mikhail D. Lukin, submitted 15 Oct 2026, 46 pages. Abstract: "we introduce an evolutionary framework in which large language models (LLMs) propose circuit designs and an independent evaluator verifies and scores them … In seven of the eight tasks, the discovered circuits significantly reduce both Toffoli and qubit counts relative to the state of the art. In the eighth, the search discovers a new reversible architecture for prime-field modular inversion." Body: "We search over these circuit-generating programs with OpenEvolve [33], using Claude Mythos 5 [28] to propose architectures and program rewrites. Each of the eight searches uses a fixed, hand-written task specification"; "In the worst case, 35 stack entries (665 qubits) would be needed. Under the DQI input distribution, a second stack entry is required with probability 1.0×10−4, so the discovered circuit allocates only one stack entry (19 qubits instead of 665) and permits failure on these rare inputs."
- A text search of the paper did not find the post's "17x fewer gates" or "factor of 12" in those words; they remain the post's figures.

**On the page:** caveat appended; nothing else changed.

## 18. Q9, a new item: neural decoders on Quantinuum's Helios colour-code data

**VERIFIED.**

- arXiv 2610.24077 v1, "Quantum error correction well below the color code threshold", Ali Lavasani and 22 others, submitted 16 Oct 2026. Abstract: "we demonstrate below-threshold operation of triangular color codes with distances d=3,5, and 7 on Quantinuum's Helios trapped-ion quantum processor … we achieve logical error rates as low as 5(+4/−2)×10−6, and demonstrate error suppression by over an order of magnitude, Λ=12(+3/−2) … We compare logical performance for existing near-optimal algorithmic decoders, and both convolutional neural network and transformer-based neural network decoders capable of real-time decoding an order of magnitude faster than the syndrome extraction rate." Body: "we train two complementary neural-network decoders, a convolutional neural network (CNN) and a round-token transformer (RTT) on emulator data and apply them to the hardware data for memory experiments without further fine-tuning"; "The algorithmic decoders are technically indistinguishable within 1-σ error bars, and the two neural-network decoders achieve comparable logical performance to algorithmic decoders … suppression factors of Λ_Tesseract=12, Λ_Frontier=11, Λ_CNN=7 and Λ_RTT=8"; "While Tesseract achives near optimal performance, it is generally not fast enough to be used in real time"; "while all decoding in this work has been done offline, the syndromes have been fed to the streaming decoders one round at a time"; per-round GPU times "0.26, 0.36, 0.52 ms for the CNN and … 0.22, 0.25, 0.35 ms for the RTT"; "there could still be error channels on the device that are not captured by the emulation."
- https://www.quantinuum.com/blog/quantinuum-closes-in-on-one-million-error-free-operations (October 19, 2026): "we ran for 580,000 shots (29k shots, each one having 20 rounds, and observed 3 failures)".

**On the page:** added as item Q9 (tier 2, llm false, physical true, quantum true, preprint, 2026-10, P 8, H years, W 1.5, C 0.8); LADDER row matter false, necessary false, leap none, qubits true.

## 19. Q10, a new item: Google's formally verified quantum programs

**VERIFIED.**

- arXiv 2611.09822 v3, "Discovering formally verified quantum programs with AI", 25 authors (Shirobokov, Jaderberg, … Babbush, Chaudhuri, Kohli; affiliations Google DeepMind and Google Quantum AI), submitted 6 Nov 2026, v3 16 Nov 2026. Abstract: "we build a quantum program library in the Lean theorem prover in which Gemini 4 agents synthesize novel programs against formal problem specifications and verify their correctness and cost … Our results improve on prior baselines for parallel search (up to 2.57x), quantum arithmetic (290x), and simulations relevant to fusion, photochemistry and drug-metabolism by 12x, 8x and 2.5x respectively … lets researchers design algorithms that today's classical and quantum computers cannot test". Body: "a 290× spacetime reduction for fixed-point arcsin, and 11.8×, 8.22× and 2.49× reductions on simulations relevant to fusion, photochemistry and drug metabolism"; "369,800 (100 qubits, 3,698 T gates), 290× below the baseline"; "reducing resource costs by 290× for arcsin (combining classical and formal search)"; "Researchers and domain experts choose the problems and carefully prepare faithful formal specifications."

**On the page:** added as item Q10 (tier 3, llm true, physical false, quantum true, preprint, 2026-11, P 6, H years, W 1.5, C 0.8); LADDER row matter false, necessary true, leap none, qubits true.

## 20. M7, a new item: ElementsClaw, four superconductors

**VERIFIED** against the preprint. The search engine reports an ICML 2026 acceptance; the arXiv record carries no such note and `icml.cc` was not opened, so the label is preprint.

- arXiv 2604.23758, "Agentic Fusion of Large Atomic and Language Models to Accelerate Superconductor Discovery", Mingze Li, Yu Rong and 17 others (Gaoling School of Artificial Intelligence, Renmin University of China; DAMO Academy, Alibaba Group; Hupan Lab; others), v1 26 Apr 2026, v3 4 May 2026. Abstract: "ElementsClaw, an agentic framework for materials discovery that orchestrates a suite of Large Atomic Model (LAM) tools finetuned from our proposed 1-billion-parameter model Elements for numerical computation, while leveraging Large Language Models (LLMs) for semantic reasoning … rediscovers 66 experimentally verified superconductors that are absent from the standard SuperCon3D database. Scaling to 2.4 million equilibrium crystals, ElementsClaw identifies 68,000 high-confidence candidates in just 28 GPU hours … Guided by the agent's reasoning, we experimentally synthesize and verify four novel superconductors: the motif-guided Zr3ScRe8 (Tc = 6.5 K), the de novo generated HfZrRe4 (Tc = 5.9 K), the structurally reinterpreted Zr4VRe7 (Tc = 3.5 K), and the database-latent Hf21Re25 (Tc = 2.5 K)."
- Body: "Guided by human expertise, the agent first curates labeled superconducting instances via Elements-T screening and GPT-5-driven literature synthesis"; "After manual verification, the candidates are classified into 158 literature-verified superconductors, 385 verified non-superconductors and 981 unve[rified]"; "we execute the GPT-5.4 extraction pipeline over three independent times … we employ Opus-4.6 for a secondary review"; "we select Hf21Re25 as a representative database-latent validation case. Arc-melting synthesis followed by PXRD refinement confirms the target phase … Electrical transport measurements reveal a superconducting transition with Tc onset = 3.0 K and Tc zero = 2.0 K"; "ElementsClaw identifies Zr4VRe7, previously reported in the GNoME … dataset … with an orthorhombic structure, but predicted instead a lower-energy hexagonal configuration … Magnetic measurements reveal bulk superconductivity, with an onset Tc of 3.5 K"; "Zr3ScRe8 is selected as the primary experimental target … Transport measurements revealed Tc onset = 6.8 K and Tc zero = 6.0 K, while magnetic susceptibility showed a bulk superconducting transition near 6.5 K".

**On the page:** added as item M7 (tier 1, llm true, physical true, quantum false, preprint, 2026-04, P 6, H years, W 2, C 0.7); LADDER row matter true, necessary "arguable", leap "early sign", qubits false.

## 21. M8, a new item: kagome superconductors, Physical Review Research

**VERIFIED** bibliographically and against the preprint's text; the APS page **COULD NOT OPEN** (403).

- Crossref record for 10.1103/lpqj-7hyg: "Machine-learning-guided discovery of kagome superconductors YRu3B2 and LuRu3B2", *Physical Review Research* 8(2), 023308, published 17 June 2026, CC BY 4.0; authors Albu Mustaf, Sajilesh K. P., Mishra, Deng, Jiang, Hiorth, Lamponen, Gutierrez-Amigo, Törmä, Marques, Bernevig, Morosan; `has-preprint` arXiv 2512.16945. Deposited abstract: "We report the experimental discovery of bulk superconductivity in two kagome lattice compounds, YRu3B2 and LuRu3B2, which were predicted through machine-learning-accelerated high-throughput screening combined with first-principles calculations … Tc = 0.81 K for YRu3B2 and Tc = 0.95 K for LuRu3B2".
- arXiv 2512.16945 (full text): "we performed an ML-accelerated high-throughput screening of the entire 1:3:2 kagome family and identified several stable materials predicted to exhibit superconductivity. Here, we report the first successful experimental confirmation of bulk superconductivity in one of these predicted systems: YRu3B2. Furthermore, we report a second isostructural, new superconductor, LuRu3B2. The Lu compound was initially overlooked in our high-throughput predictions [14] because its calculated phonon spectrum exhibits weakly imaginary modes"; "The elements were arc-melted on a water-cooled copper hearth in an argon atmosphere"; "confirmed through magnetization, specific heat, and resistivity measurements with superconducting volume fractions close to 100%."

**On the page:** added as item M8 (tier 2, llm false, physical true, quantum false, peer-reviewed, 2026-06, P 6, H years, W 1.5, C 0.9, as M6); LADDER row matter true, necessary "arguable", leap "early sign", qubits false.

## 22. M9, a new item: Anthropic, "Testing Claude on real-world electronics design", 9 November 2026

**VERIFIED** against the post; each passage below was matched word for word in the page text.

- https://www.anthropic.com/research/claude-electronics-design (Published Nov 9, 2026; Science): "asking Claude Fable 5.2 to design three electronic devices: a speakerphone, a voice-assistant hub, and a handheld virtual pet"; "directed human engineers to build prototypes that worked without any fixes to their circuitry"; "Diode assembled the circuit boards and ran the firmware, under Claude's direction. The final result was a prototype of a speakerphone that still works after weeks of use."; "Claude ran these checks itself"; "Diode manufactured all three boards directly from Claude's design files, without any back-and-forth over adjustments."; "All three of these devices are still prototypes: they haven't been through electrical validation, antenna tuning, thermal testing, or certification, and they weren't designed for mass production. Since Claude wasn't connected to test equipment or to the machines that make and assemble circuit boards, engineers at Diode had to physically build and test the prototypes."; footnotes: "Anthropic has a commercial relationship with Diode." and "Overall, their prompting was minimal and limited to short directives (e.g., "clean up the schematic" and "continue")."
- The post links no paper or data release. It cites an OpenAI post on designing a handheld device (openai.com/index/accelerating-engineering-for-the-physical-world/), which could not be opened and is not on the page.

**On the page:** added as item M9 (domain electronics, tier 1, llm true, physical true, quantum false, company-reported, 2026-11, P 7, H now, W 1.5, C 0.6, as M4); LADDER row matter true, necessary false, leap "early sign", qubits false. The chart plots electronics with the materials and chips marker.

## 23. P11, a new item: machine-learning control on DIII-D, Nuclear Fusion

**VERIFIED** bibliographically and against the preprint's text. The quotations are from arXiv v1; the journal version was not compared line by line.

- Crossref record for 10.1088/1741-4326/ae7f9d: "Enabling integrated AI control on DIII-D: a control system design with state-of-the-art experiments", *Nuclear Fusion* 66(7), 076050, published online 2 July 2026, CC BY 4.0; authors Rothstein, Farre-Kaga, Butt, Shousha, Erickson, Wakatsuki, Steiner, Kim, Jalalvand, Kolemen (Princeton University, Princeton Plasma Physics Laboratory, National Institutes for Quantum and Radiological Science and Technology). Abstract: "We present the design and application of a general algorithm for Prediction And Control using MAchiNe learning (PACMAN) in DIII-D … We also describe several successful ML control experiments in DIII-D using this algorithm, including a reinforcement learning controller targeting advanced non-inductive plasmas, a wide-pedestal quiescent H-mode ELM predictor, an Alfvén Eigenmode controller, a Model Predictive Control plasma profile controller and a state-machine TM predictor-controller."
- arXiv 2511.08818 v1 (11 Nov 2025), section III.1: "an RL based βN and internal transport barrier (ITB) controller which demonstrates 'full ML control' where the outputs of an ML algorithm fully decide actuator commands, subject to hard coded machine safety actuator limits … a similar RL controller was trained offline using the RAPTOR code as a simulator environment … this RL controller needed PACMAN to run at 50 ms cycle time and this was achieved"; Figure 5: "DIII-D shot 204975 where the RL ITB controller was used to control βN and ITBs"; "The model block outputs request for P_NBI,on-axis, P_NBI,off-axis, and P_ECH."

**On the page:** added as item P11 (tier 2, llm false, physical true, quantum false, peer-reviewed, 2026-07, P 9, H now, W 1.5, C 0.9); LADDER row matter true, necessary "arguable", leap "early sign", qubits false.

---

## Looked at on 17 November 2026 and left off the page

- **NVIDIA, IBM and Fermilab, 16 November 2026.** https://nvidianews.nvidia.com/news/nvidia-announces-collaboration-with-ibm-and-fermi-national-accelerator-laboratory-to-launch-quantum-classical-codesign-platform-plus-error-correction-breakthrough-to-advance-practical-quantum-computing : "NVIDIA today announced plans for new collaborations with IBM and the U.S. Department of Energy's Fermi National Accelerator Laboratory"; Fermilab's Anna Grassellino: "This proposed platform would combine NVIDIA's computing capabilities with IBM's quantum technologies and Fermilab's scientific expertise"; on the decoder: "A classical algorithm called a decoder interprets measurement data to identify likely errors" and "NVIDIA's new TCBP-JOBS decoding algorithm accelerates the computationally intensive parts of quantum error-correction research by up to 13,000x". The paper, arXiv 2611.21321 (Howe, Maurya, Olle, Basov, Li, Lietz, Young, Svore, 16 Nov 2026): belief propagation with an ordered-statistics beam search on GPUs; its learned part is "A multilayer perceptron with two hidden layers of 16 units … the entire model has only 529 weights"; the 13,000× is "against unsparsified long-beam Tesseract … on the bivariate-bicycle codes", with "Serial speedups over Tesseract's sparsified presets range from 10× to 7,400×", and "rare-event splitting on the gross code shows that Tesseract is more accurate" at lower error rates; the tests are simulated circuits. Left out because the platform is a plan and the decoder is a conventional algorithm on GPUs that its authors do not present as an AI result.
- **In biology, which James set aside on 2 June 2025:** Anthropic's vault-particle structure (4 Nov) and DeepMind's AlphaGenome 2 (11 Nov, per coverage).
- **Simulation or theory only, preprints of the window:** an LLM agent that designs ion-implantation recipes against a simulator (arXiv 2611.03795); the Exponential Time Hypothesis refutations, which are computer science (OpenAI's is in the repository of item P9).
- **Company announcements with no paper found:** Quantum X Labs' decoder on IBM processors (9 Nov), SuperMatics, a University of Nottingham self-driving laboratory (14 Nov, per coverage).

## What changed in `data/items.json` on 17 November 2026

| Item | Fields changed | Source |
|---|---|---|
| P10 | title, who, what, verification → preprint, W 2 → 3, C 0.3 → 0.8, url, caveat (appended) | github.com/yang-mills-group/YM README and docs/assessment-1.pdf; OpenAI-YM-20261028 README |
| Q8 | caveat (appended) | arXiv 2610.22367 |
| Q9 | new item | arXiv 2610.24077; quantinuum.com post of 19 Oct 2026 |
| Q10 | new item | arXiv 2611.09822 |
| M7 | new item | arXiv 2604.23758 |
| M8 | new item | Crossref 10.1103/lpqj-7hyg; arXiv 2512.16945 |
| M9 | new item | anthropic.com post of 9 Nov 2026 |
| P11 | new item | Crossref 10.1088/1741-4326/ae7f9d; arXiv 2511.08818 |

No caveat text removed. No label, flag or rating of any item on `main` changed; the P10 changes are to an item added on 27 October. `data/ladder.json` gained rows for Q9, Q10, M7, M8, M9 and P11, and the `why` of P10 was reworded; no rating of an existing row changed. The ratings of the new rows are proposals in the author's voice, for the author to confirm.

---

# Check of 23 November 2026

One item was added on 23 November 2026, at the author's request, although it is mathematics and not physics or engineering.

## 24. X2, a new item: the Riemann Hypothesis, proved in Lean by Levent Alpöge working with Claude

**VERIFIED** against the author's note and the certifying statement, both opened. The file hash of the note (SHA-256 `3fc97784…cfeb8d`, 245,114 bytes) matches the hash recorded independently in github.com/tamnd/riemann-lean `SOURCE.md`.

- https://alpo.ge/remark.pdf (four pages, unsigned and undated; released 20 Nov 2026 per the statement below): "I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis. In fact, the method easily extends much further, resolving the so-called Generalized Riemann Hypothesis, and I expect, with more time, the Extended Riemann Hypothesis too. Claude and I have also formalized the arguments without assumptions." "Claude and I have had a great time together with such breadth in recent months, but this time Claude far outpaced me near the finish line." "I guided us to the right situation analogous to that toy setting, and then Claude began to leave me in awe." "The argument is incredibly long at the moment, and while its formalization is finished and it is routine to produce a huge, unreadable document containing sufficient detail, in my view of my path I have just taken a step." "This puts us in the rather extraordinary situation this age has made possible, in which I am presenting the world with a complete argument before having mastered a massive neighbourhood around its mathematics. It being obviously inappropriate to attempt to post some massive unreadable travesty of "slop", I decided to only present Lean." Footnote: "I of course amused myself, and hit 250,000+ pages." On the timeline it gives: "a rough timeline Claude provided after a thorough search", running from "10/6/26: Stepanov determinant" to "11/16/26: GRH", with the note "The parts in which Claude is the expert and not me I am sort of paraphrasing a "slop" summary, which might make zero sense". The note names no Claude model and no employer; it refers to "Our leadership" and to having "messaged Dario".
- https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ ("Lean verification of the Riemann Hypothesis", Lean and Mathlib communities, 2026-11-21 13:55): "Joint statement by the Lean and Mathlib communities, endorsed by the Lean FRO and the Mathlib Initiative. On November 20, 2026, Levent Alpöge released a proof of the Riemann Hypothesis as a Lean library comprising 17 million lines of code. We have full confidence that Alpöge's proof of the Riemann Hypothesis is correct, and we congratulate him on this achievement." "The codebase depends directly only on Mathlib … We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct." "The statement of the Riemann Hypothesis is correct. This statement is part of Mathlib: RiemannHypothesis and has been carefully vetted by experts in Lean and number theory." "By now, dozens of people have reported correct compilation of the codebase, reproducing the same raw proof export file." "That statement was compared against the theorem proved by Alpöge using two independent tools (comparator and con-leche –compare), both confirming that the theorem proved in Alpöge's library is exactly Mathlib's statement of the Riemann Hypothesis." "The exported raw proof has been checked by several proof checkers, including Lean's official kernel, the con-leche and con-ron checkers, and several independent checkers contributed by third parties and implemented in different programming languages." "We look forward to all the activity in the mathematical community that will help explain the new ideas in this proof." The statement does not mention the Generalized Riemann Hypothesis or Dirichlet L-functions.
- github.com/tamnd/riemann-lean, a mirror of the release, `lean/src/Main.lean`: five theorems, `riemannHypothesis : RiemannHypothesis`, `riemannZeta_eq_zero_re`, `LFunction_ne_zero_of_half_lt_re`, `LFunction_eq_zero_re` and `LFunction_eq_zero_re_of_isPrimitive`; its README: "The release has 175,187 Lean files, about 17.4 million lines and about 1.06 million declarations."
- https://www.claymath.org/ (front page, 23 Nov 2026): the latest news item is still "11 September 2026 Navier-Stokes Announcement".
- From coverage only, not opened at a primary source: that the author works at Anthropic; an independent run report by Andrew Sutherland at math.mit.edu (linked from the statement); and a separate human-written proof announced the same day, which is not on arXiv under that title and is not assessed here.
- To re-check at the next update: a written proof and its refereeing, Clay's position, the Dirichlet part, and the human-written proof.

**On the page:** added as item X2 (domain mathematics, tier 3, llm true, physical false, quantum false, preprint, 2026-11, P 1, H someday, W 4, C 0.9); LADDER row matter false, necessary true, leap none, qubits false, proposed for the author to confirm. The chart plots mathematics with the cryptography marker, and the legend says so.

## Looked at since 17 November 2026 and left off the page

- **OpenAI, "Advancing chip design with our models".** https://openai.com/index/advancing-chip-design-with-our-models/ could not be opened (`openai.com` refuses automated clients). Coverage describes model-assisted design of arithmetic circuits in the Jalapeño inference chip built with Broadcom. It would sit beside M4 if the post confirms model-designed circuits in fabricated silicon; no primary source was read, so nothing was added.

---

# Checks of 26 November 2026

Research for 17 to 26 November 2026: three items added and four updated. Open from the session that wrote them: `anthropic.com`, `arxiv.org` (records and full-text HTML), `github.com` raw files, `alpo.ge`, `claymath.org`. Still refused to automated clients: `openai.com`. Not opened: `hexagonmath.org`.

## 25. P12, a new item: Anthropic, "Claude solves two open problems in the physics of black holes", 17 November 2026

**VERIFIED** against the post. The two preprints it links (hexagonmath.org/2611.00175v1 and /2611.00174v1) were not opened.

- https://www.anthropic.com/research/claude-black-hole-physics (Published Nov 17, 2026; Science): "In the first, it completed a calculation that physicists set up more than 20 years ago, but which had never been solved. Claude's result showed that a sudden transition associated with the formation of black holes persists even where spacetime no longer has a definite shape. In the second, Claude found the exact limit of the simplest version of a technique used to test candidate theories of quantum gravity." "In 2003, a group of physicists set out the calculation that would settle the question, but it was extremely complex and was never completed … It showed that the phase transition is abrupt." "Neither result describes our own universe directly, and neither has practical applications".
- On method: "an Anthropic researcher, Hongbin Chen, was testing Claude's capabilities as a side project … Claude came back hours later with 22 candidates, and Hongbin set up separate agents to work on each one … The agents ran in the background, with no special setup, for about six weeks." "Weeks after one of the agents reached a solution, a physicist, who had independently used Claude to tackle the same problem, shared his result … The two solutions used different methods, so they were a useful check on each other." On the bootstrap result: "One half of the final proof, showing that the ceiling can't be lowered, follows the strategy of the OpenAI proof. In September, the results were formally verified in Lean, a computerized proof checker. Claude then wrote the paper with minimal guidance, and a physicist checked every main result."
- Conclusion: "Neither result settles the question of quantum gravity, or even comes close to doing so".

**On the page:** added as item P12 (tier 3, llm true, physical false, quantum false, preprint, 2026-11, P 3, H someday, W 2, C 0.8); LADDER row matter false, necessary true, leap none, qubits false.

## 26. P13, a new item: blow-up for the unforced three-dimensional Euler equations

**VERIFIED.**

- arXiv 2611.26772 v1, "Finite-Time Singularity Formation for the Three-Dimensional Euler Equations", Levent Alpöge, Tristan Buckmaster, Matei P. Coiculescu, submitted 19 Nov 2026; comments: "55 pages, 3 figures, LLM-assisted and Lean formalized". Abstract: "We construct smooth periodic initial data for the three-dimensional incompressible Euler equations whose solution blows up in finite time. The velocity remains bounded, while the vorticity magnitude at the origin tends to infinity."
- Section 1.7: "AI statement. We used Claude and Codex throughout this work. The first proof without force was written by Anthropic models from the drafts on the Euler equations with forcing and on the hypodissipative Navier–Stokes equations described in Subsection 1.6 … We then rewrote it with Claude and Codex under our direction … In the course of this we replaced parts of the argument by ideas of our own, which the models implemented."
- Section 1.6: "Before OpenAI released its paper on the unforced Euler equations, the first and second authors had completed a second proof of blow-up for the Euler equations with smooth forcing … this unreleased proof uses the same Craik–Criminale amplification mechanism as OpenAI's paper".
- https://github.com/mcoiculescu/EulerBlowupPublic, README: "a Lean 4 formalization by the authors of the arXiv version of the manuscript, in one-to-one correspondence with its proof … These theorems depend only on the axioms `propext`, `Classical.choice` and `Quot.sound`, and the sources contain no `sorry`." Exceptions: "Corollary 8.3 cites the periodic Beale–Kato–Majda criterion, which is not formalized."
- Not opened: OpenAI's paper on the unforced Euler equations.

**On the page:** added as item P13 (domain fluids, tier 3, llm true, physical false, quantum false, preprint, 2026-11, P 7, H decades, W 3, C 0.8); LADDER row matter false, necessary true, leap none, qubits false.

## 27. P14, a new item, and P8: a claimed blow-up for the Navier–Stokes equations without force

**VERIFIED** that the claim is made and what is and is not released; the proof itself cannot be checked yet.

- https://github.com/tristanbuckmaster/navier-stokes, `paper/finite-time-blow-up-navier-stokes.pdf` ("Finite-time blow-up for the Navier–Stokes equations", Levent Alpöge and Tristan Buckmaster; README: "79 pages, version of 20 November 2026"). Abstract: "We prove that there exist smooth, compactly supported, divergence-free initial data on R3, and smooth divergence-free initial data on the torus T3, for which the solutions of the three-dimensional Navier–Stokes equations without force blow up in finite time. This disproves the statements (A) and (B) of the Millennium Prize problem as formulated by Fefferman, and hence proves the statements (C) and (D) … The discretely self-similar solution is obtained from a certificate: an approximate solution that satisfies explicit inequalities. The certificate will be released soon; its hash is 3f7a335b84b6c7631742cacc5343dfcd11cf72f5221ff79b2b9268790b4b22c5." Section 1.6: "AI statement. We used Anthropic models (Claude) throughout this work, and no others."
- The repository's README: "The formalization contains no data. The certificate whose hash the paper gives is not in this repository; the paper says that it will be released. That the certificate satisfies the conditions of Appendix B is verified by a rigorous computation, involving interval arithmetic (128 bits of precision, with the Arb library through FLINT), which is not part of the formalization and is not in this repository either." "The source of the paper is not in this repository." "The patched package was not rebuilt when this repository was assembled."
- An arXiv search by author for 17 to 26 November returned the Euler paper only; the Navier–Stokes paper is not on arXiv.
- https://www.claymath.org/ (front page, 26 Nov 2026): the latest news item is still "11 September 2026 Navier-Stokes Announcement".

**On the page:** added as item P14 (domain fluids, tier 3, llm true, physical false, quantum false, preprint, 2026-11, P 7, H decades, W 4, C 0.4); LADDER row matter false, necessary true, leap none, qubits false. P8's caveat appended: its first words, "Unforced case still open", are kept and corrected.

## 28. P10 (Yang–Mills). The group's summary of OpenAI's second submission

**VERIFIED.**

- https://github.com/yang-mills-group/YM, README ("Updated 25 November 2026"): the first package is now described as "OpenAI's submission of 27 October 2026", with "Submission dates record when the group received the materials; the October archive retains its original filename date." The table lists "OpenAI, 4 November 2026 | November summary, 25 November 2026 | Verification records and AI-generated initial draft reports" and "Alpöge and Sussman, 15 November 2026 | work in progress".
- https://github.com/yang-mills-group/submissions, `docs/assessments/november-4-assessment.pdf` ("OpenAI Yang–Mills: November assessment … 25 November 2026"): "This supplements our October assessment. OpenAI's November submission strengthens the checks that the construction has the intended Yang–Mills fields and short-distance behavior. Its principal addition is matching to a specified perturbative reference at every finite order. Agreement of that reference with conventional Yang–Mills perturbation theory remains under review; human review so far is limited." "Both combined targets passed Comparator with standard Lean axioms only. Neither release establishes a mass gap or a unique infinite-volume limit." "It does not assert convergence of the series." "Supporting initial draft reports (AI-generated)".

**On the page:** `what` and `who` updated (submission date, the second submission); caveat appended. No label or rating changed.

## 29. P9 (OpenAI's catalogue). The additions of 23 and 24 November

**VERIFIED** (raw `README.md` and `history.md` of github.com/openai/math, fetched 26 November 2026).

- README: "The current catalogue contains 730 manuscripts organized into 375 families."
- history.md, "November 23, 2026": "*VP and VNP are different*. This result was obtained on November 6, 2026." "November 24, 2026": "We have added nine manuscripts across two result families, with Lean formalizations of selected results from each manuscript." Family 379, "Euclidean tensor geometry and its applications to complexity and combinatorics", seven manuscripts, among them "The matrix multiplication exponent is nine fourths", "Circuit lower bounds for Hamiltonian cycle and the permanent" and "An exponential bound for sunflowers". Family 380: "*Strongly polynomial linear programming* gives a deterministic strongly polynomial algorithm for linear programming, answering Smale's ninth problem." and "*Superpolynomial graph diameter of simple polytopes* disproves the polynomial Hirsch conjecture for bounded simple rational polytopes."
- These are complexity theory and combinatorics. They are noted on P9 because that item is the catalogue; none is a physics result.

**On the page:** `what` and caveat appended. No label or rating changed.

## 30. X2 (Riemann Hypothesis). Status on 26 November, and the author's employer

**VERIFIED.**

- https://alpo.ge/remark.pdf fetched again on 26 Nov 2026: same SHA-256 as on 23 Nov (`3fc97784…`), so the note is unchanged. The index page lists no written proof.
- https://alpo.ge/ : the heading reads "Levent Alpöge (pt&rl, anthropic, pbc / junior fellow, harvard sof …)", with "anthropic, pbc" linked to anthropic.com. This replaces "according to coverage" for his employer.
- https://www.claymath.org/ : nothing newer than 11 September 2026.
- From coverage only: a human-written proof by another author, posted the same day, which Scientific American says has not been verified by anyone; not on the page.

**On the page:** `who` no longer says "per coverage"; caveat appended.

## Looked at for 17 to 26 November 2026 and left off the page

- **OpenAI, "Advancing chip design with OpenAI models" (18 Nov, per coverage).** Still could not be opened; coverage says it reports model-made improvements in the Jalapeño chip and in AMD designs. It would be the strongest candidate of the period for step 1 of James's test, and it stays off until the post or a paper behind it has been read.
- **OpenAI, "Searching for distant planets with Astra" (24 Nov).** Not opened; coverage says amateurs flagged planet candidates in NASA data and that none is confirmed.
- **OpenAI, protein design with GPT-6 (24 Nov).** Biology.
- **Architect Labs, the Frostbite CPU (18 Nov).** A company post, not opened; coverage says agents designed a processor down to layout and that nothing has been fabricated.
- **arXiv, 17 to 26 Nov, no item made or measured anything new:** a layout benchmark for two-dimensional quantum devices (2611.30043), an agent on a mass-spectrometry instrument in an organic-dye campaign (2611.25043), a neural decoder for transversal gates in simulation (2611.31607), agent-built bases for Feynman integrals (2611.26688).
- **Not results:** a US Department of Energy award to Harvard and QuEra for AI-designed error correction; the launches of GPT-6.2 Astra and Gemini 4 Neon; DeepMind's post on quantum algorithms, which is the work of item Q10.

## What changed in `data/items.json` on 26 November 2026

| Item | Fields changed | Source |
|---|---|---|
| P12 | new item | anthropic.com post of 17 Nov 2026 |
| P13 | new item | arXiv 2611.26772; github.com/mcoiculescu/EulerBlowupPublic README |
| P14 | new item | github.com/tristanbuckmaster/navier-stokes, paper of 20 Nov 2026 and README |
| P8 | caveat (appended) | as P14; claymath.org |
| P9 | what, caveat (appended) | github.com/openai/math README and history.md |
| P10 | what, who, caveat (appended) | github.com/yang-mills-group/YM README; november-4-assessment.pdf |
| X2 | who, caveat (appended) | alpo.ge; claymath.org |

No caveat text removed; no label, flag or rating of an existing item changed. `data/ladder.json` gained rows for P12, P13 and P14, proposed for the author to confirm. None of the three reaches step 1 of James's test.

## 31. P15, a new item, added later on 26 November 2026: a proposed quantization of gravity

**VERIFIED** against the preprint.

- arXiv 2611.34924 v1, "An algebraic quantization of gravity from the null cone", Venkatesa Chandrasekaran (Leinweber Institute for Theoretical Physics, Stanford University), submitted 25 Nov 2026, "54 pages + appendices, 34 figures". Abstract: "We propose a background independent quantization of vacuum general relativity on four dimensional Lorentzian spacetimes … As a check, we compute the amplitude for graviton pair creation and annihilation on a null cone nonperturbatively in G_N and find a finite closed form expression, even though expanding first in G_N yields a logarithmic divergence. We next use diffeomorphism invariance of the path integral to show that a macroscopic causal diamond with a given maximum size has a finite dimensional Hilbert space. From the Lorentzian trace we obtain the Bekenstein Hawking entropy for marginally trapped surfaces and calculate its logarithmic correction for large Schwarzschild black holes, recovering at one loop the coefficient Sen obtained through Euclidean methods. We end by deriving the semiclassical Einstein equations to one loop as the low energy limit of this theory."
- Acknowledgements: "I also thank Sam Altman, Sebastien Bubeck, and my OpenAI colleagues for encouragement throughout the project. Several of the calculations and proofs in this paper were developed through detailed, back and forth collaboration with GPT-6 Astra over the course of many months, amounting to ∼ 400M total tokens spent; I thank OpenAI for providing this compute."
- The abstract does not mention AI. A text search of the paper found no other statement about the model, no formal verification, and no proposed experimental test.

**On the page:** added as item P15 (tier 3, llm true, physical false, quantum false, preprint, 2026-11, P 3, H someday, W 3, C 0.5); LADDER row matter false, necessary "arguable", leap none, qubits false, proposed for the author to confirm.

---

# Additions of 30 November 2026, under a looser rule

On 30 November 2026 the maintainer changed the rule for what the James page lists (see CONTRIBUTING.md, rule 1): a credible report of a capability is enough, verified or not, provided the entry says what it rests on. Ten items were added that day. Most had been looked at earlier and left off because their source could not be opened or nothing had been built. Each such caveat begins "Not verified here:". What was and was not read:

| Item | What it is | Read at the source | Not read |
|---|---|---|---|
| Q11 | Anthropic's reported quantum algorithm against structured lattices | Scott Aaronson, "Now It Can Be Told", scottaaronson.blog/?p=10405, 30 Nov 2026 | The paper, unreleased at the time; Anthropic's site showed no announcement yet |
| Q12 | Aaronson–Ambainis conjecture | Aaronson, scottaaronson.blog/?p=10295, 8 Nov 2026 | Physical Superintelligence's post and Lean certificate |
| Q13 | Quantum X Labs decoder | Nothing; headline and coverage | The press release of 9 Nov 2026 |
| Q14 | Gemini 4 Argon and AlphaQubit | Nothing; a search engine's rendering of Pushmeet Kohli's post of 13 Oct 2026 | The post on x.com |
| M10 | OpenAI chip design | Nothing; press coverage of Hot Chips and of the post | OpenAI's post of 18 Nov 2026 (openai.com refuses automated readers) |
| M11 | OpenAI handheld device | Nothing; press coverage | OpenAI's post of 3 Nov 2026 |
| M12 | Frostbite processor | Nothing; Tom's Hardware and others | Architect Labs' post of 18 Nov 2026 |
| M13 | Nottingham pyrochlore coatings | arXiv 2511.21297 abstract and record (26 Nov 2025) | The university's announcement of 26 Oct 2026; the dual-phase detail is from a search summary of the preprint |
| P16 | Planet candidates with Astra | Nothing; press coverage | OpenAI's post of 24 Nov 2026 |
| P17 | Grad's conjecture | arXiv 2609.24739 abstract and record (21 Sep 2026) | The paper's statement on language models; the Landreman and DeepMind papers |

Passages relied on for Q11, from Aaronson's post: "it appears that Anthropic is going to imminently release a paper entitled "Quasi-Polynomial Quantum Algorithms for Integral Lattices and Module Lattices of Small Rank Over Power-of-Two Cyclotomic Rings."" "Specifically, assuming (as I henceforth will) that the claimed result is correct, the structured lattice problems called RingLWE and ModuleLWE can no longer be considered quantumly hard. The AI discovered a quasipolynomial (meaning, n^polylog(n)) time quantum algorithm to solve these problems, albeit one whose constants are apparently bad enough to render it impractical, even supposing you had a scalable quantum computer capable of running (e.g.) Shor's factoring algorithm." "this is a huge development in cryptanalysis, but not an imminent danger to current encryption: firstly because the attack needs a quantum computer, secondly because of the huge constants, thirdly because these ModuleLWE-based systems apparently aren't used in isolation even when they're currently used." "stuff like generic LWE and lattice problems, which are apparently still standing".

Passages for Q12, from Aaronson's post of 8 Nov: "a startup called Physical Superintelligence has announced a proof of the AA Conjecture, specifically showing that there's a variable of influence at least ~1/d6, which they say they obtained using their proprietary research harness on an internal Claude model. (What role the harness played, compared to the internal model, is something I don't know.) The effort was led by David Turturean and Jim Halverson at PSI." "there's a Lean certificate, and secondly, human experts … have already gone over it and understood it." "No, this doesn't kill quantum supremacy, or change how we build quantum computers".

Still left off, for reasons other than verification: NVIDIA's decoder of 16 Nov (its authors present it as a conventional algorithm, not an AI result); biology (protein binders, vault particles, AlphaGenome 2, GPT-6 protein design), which James set aside; and pure computer science such as the Exponential Time Hypothesis, VP versus VNP and the Unique Games Conjecture, apart from what item P9 already notes.

Ladder rows for all ten are proposals for the author to confirm. Three reach step 1 of James's test (M10, M11, M13); none reaches step 2.

# Update of 1 December 2026

The scheduled two-week update. One day had passed since the additions of 30 November, so most of this is the backlog named then and the release of Anthropic's lattice papers. The looser rule of 30 November applies: an entry says what it rests on. Six items were added (Q15, Q16, M14, M15, M16, M17) and one was revised (Q11).

| Item | What it is | Read at the source | Not read |
|---|---|---|---|
| Q11 | Anthropic's lattice papers, now released | github.com/anthropics/formal-math: the root README and `lattices/README.md`; paper 1 (283 pages), its abstract, contents and the passages on limits and on ML-KEM; Aaronson's update of the evening of 30 Nov at scottaaronson.blog/?p=10405 | The proofs (not built here); papers 2 to 4; the statement of the Cryptography Incident Review Group at cirg.org (host not reachable from here); Chris Peikert's thread on x.com |
| Q15 | Agent-run neutral-atom processor | arXiv 2611.36787 abstract (27 Nov 2026); the full text searched for the model used | The results in detail; the authors' affiliations |
| Q16 | T-gate reduction by an agent loop | arXiv 2611.33509 abstract (24 Nov 2026) | The full text |
| M14 | DiffSyn zeolite | arXiv 2509.17094 abstract (21 Sep 2025); Crossref record of doi 10.1038/s43588-025-00949-9 (Nature Computational Science, 2 Feb 2026) | The journal article |
| M15 | PoLARIS nanoplatelets | Crossref record of doi 10.1038/s41467-026-72765-2 (Nature Communications, 4 May 2026): title, authors, date | The article and NC State's announcement; the figures are from a search summary of the announcement |
| M16 | BEE-NET superconductors | arXiv 2503.20005 abstract, versions 1 and 2; Crossref record of doi 10.1038/s41524-026-01964-8 (npj Computational Materials, 27 Jan 2026) | The journal article |
| M17 | AIMS microscope agent | arXiv 2607.16544 abstract (17 Jul 2026); the full text searched for the model used | The results in detail |

## Q11, passages

Paper 1 is titled "Galactic quasi-polynomial quantum algorithms for integral and module lattices", by "Anthropic", dated November 2026. The title Aaronson relayed on 30 November was a different one. From the abstract: "For module lattices of polylogarithmic rank over power-of-two cyclotomic rings, we approximate SVP, SIVP and CVP within a factor linear in the dimension. In this setting we also solve random instances of search Module-LWE with short secret and error, for suitable moduli of polynomial size". And: "The algorithms are galactic: the bounds on their running times are asymptotic, and the algorithms are not practical for the parameter sets of ML-KEM and ML-DSA."

From the overview: "The algorithms are galactic, that is, asymptotically fast but too slow for inputs of realistic size; in particular, they are not practical for the parameter sets of cryptographic standards." "Decoding and sampling in general lattices, LWE, SIS and the lattice isomorphism problem for general lattices are not treated." On ML-KEM-512: "some sampling instances have rank over Z greater than" a number the paper prints as n to the power 52·5², about 2 to the 10400.

From `lattices/README.md`: "The results were discovered by an internal research Claude model. The formalization was written by AI models." "The main theorems: 132 statements". "They assume no conjecture and no published theorem: the cited results that the proofs use are formalized as well, with their proofs." The example statement for Module-LWE has `time := 2 ^ (c * rank ^ 8 * n.log2 ^ 2)`. "That the statements say what the papers say is for the reader to judge; AI readers have compared them with the text." From the root README: "`lattices/` is not submitted to Palomar for now."

From Aaronson's update: "even while the scaling of the attack is n^O(log n) (where n is the "structure degree") for any fixed lattice rank r, it's also exponential in poly(r)." "the NIST standard ML-KEM-512 uses only r=2—so in that case, the new attack is considered to be impractical "merely" because the constant factors are galactic. Personally, I'm deeply uncomfortable with any cryptosystem whose security rests only on constant factors".

Changes to the item: title, who, what, artifact and url now describe the released paper; the caveat has an update appended; confidence goes from 0.5 to 0.7, because the paper exists and comes with machine-checked proofs, which were not checked here. The label stays `company-reported`: it is the company's own release and is not refereed. Qubit counts for the attack that appear in press coverage (21,000 in one place, billions in another) disagree with each other, are not in what was read, and are not on the page.

## Passages for the new items

Q15, abstract: "The agent is powered by a general-purpose large language model (LLM) and operates through laboratory knowledge Skills distilled from experts." "Safety boundaries for high-power laser operation are encoded in the library and enforced by deterministic checks outside the language model." "On a 87Rb Rydberg neutral-atom platform, the system executed calibration tasks over a 90-day deployment with more than 850 experimental engagements. The results demonstrate autonomous maintenance under experimentalist supervision". Full text: "The agent ran in the Claude Code harness; daily operation and maintenance during the deployment used GLM-5."

Q16, abstract: "It achieves chemical accuracy for its training data and achieved median and geometric-mean T95 reductions of 85.35% and 84.82%, respectively." "The searches started from a calibrated, nested second-order PF with uniform synthesis precision." "These classically verified results show cost savings from shared protocols across molecules and reactions".

M14, abstract: quoted in the item. Dated to the preprint, September 2025, as M13 is.

M16: version 1 of the preprint (25 Mar 2025, before the bet) does not mention synthesis; version 2 (25 Sep 2025) adds "We report the successful synthesis and experimental confirmation of superconductivity in two of these previously unreported compounds." The item is dated to version 2. The affiliation is from the authors' names and was not checked.

M17, full text: "Here we introduce AIMS, a closed-loop large-language-model (LLM) agent that operates a cryogenic MIM platform end to end." "The navigation and measurement loops of AIMS were built on Claude Opus 4". The affiliation is from the authors' names and was not checked.

## Open threads, checked 1 December and unchanged

- P10 (Yang–Mills): the review group's page was last updated 25 November; the submission of 15 November is still "work in progress".
- P14 (unforced Navier–Stokes): the repository still says the certificate "is not in this repository"; the paper is the version of 20 November.
- P9: the newest entry in OpenAI's history file is 24 November.
- X2, P13, P15, P12, P8, M7, M10, M12, Q8, Q10: nothing new found. openai.com still refuses automated readers, so M10, M11 and P16 remain unread at the source.
- James O'Beirne: no new statement found.

## Looked at and left off

- arXiv 2611.41529 (30 Nov), machine-checked costs for Grover attacks on AES and SHA-2: a formalization by a person, not an AI result. It notes that "recent AI-discovered parallel-search protocols" give "no gain for single-target key search".
- arXiv 2611.36367 (26 Nov), an agent that infers adsorbate configurations from spectra: analysis, nothing made or measured anew.
- Anthropic's other formalizations in the same repository (a refutation of the Exponential Time Hypothesis, VP ≠ VNP, 3SUM and APSP): pure computer science, left off as before.
- A newsletter's claim that DeepMind agents sped up quantum algorithms for fusion control: no primary source found.

Ladder rows for the six new items are proposals for the author to confirm. Five reach step 1 of James's test (Q15, M14, M15, M16, M17); none reaches step 2. Q15 is the first quantum item rated as touching matter: an agent physically operating a processor, where earlier ones designed circuits or decoded data.

# Addition of 4 December 2026: the P = BQP rumour (X3)

Added at the maintainer's request, under the looser rule of 30 November. It is a rumour and the entry says so in its title and caveat. It is marked contested. The label is `company-reported` because the label set has nothing closer; what companies reported, and only to the government, is "recent discoveries", not this claim.

| Part of the entry | Read at the source | Not read |
|---|---|---|
| The headlines about OpenAI and P = BQP | A screenshot, supplied by the maintainer, of a post by @MartinShkreli on x.com timed 19:54 on 4 Dec 2026, with one reply by the same account | The post on x.com; Godel Terminal; any source behind the headlines |
| The NSA advisory and the companies' statement | Scott Aaronson, "Facts only", scottaaronson.blog/?p=10430, 2 Dec 2026 with an update of 3 Dec, which quotes the advisory | The NSA's release and guidance document; the companies' joint statement (openai.com refuses automated readers) |
| Aaronson's view of the rumour | His own comments under that post and under scottaaronson.blog/?p=10387 and ?p=10405 | The podcasts he mentions |
| Valsorda's reading; the Google researcher's remark; Shkreli's shares and his bet against quantum computing | Nothing; search summaries of coverage | Filippo Valsorda's post; the posts on x.com; the coverage itself |

The screenshot, in full. Main post: "posted on Godel Terminal 5 min ago: **OPENAI DISCLOSES P=BQP TO INTELLIGENCE COMMUNITY, SOURCES **OPENAI ALGORITHM FOR P=BQP IS PRESENTLY GALACTIC, BUT NOT EXPECTED TO STAY, SOURCES **MOST CRYPTOGRAPHY WILL BE AFFECTED, CURRENT SYSTEMS WILL NOT "WEATHER THE STORM", SOURCES". Reply: "**NSA/NIST ACTIONS EXPECTED TO SOFTEN THE BLOW, SOURCES **ALGORITHM WILL LIKELY HAVE NON-GALACTIC IMPLEMENTATION, SOURCES".

Aaronson, "Facts only": "This morning, the NSA put out a press release advising "Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems," because: Frontier SI ["super intelligence"] companies have engaged with the U.S. government to responsibly disclose recent discoveries that impact the security of some cryptographic systems currently in use. This threat, alongside the existing concerns about quantum computing, presents a significant threat to cryptographic systems protecting sensitive information." Update of 3 Dec: "the unprecedented joint statement by Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, and Oracle "strongly supporting" the NSA's push to transition to post-quantum cryptography immediately." A search summary dates that statement 2 December.

Aaronson's comments. 29 Nov: "I've given ~70% odds on P≠BQP, most recently in my polylog video. But I don't actually know. Even if P=BQP, the question of quantum advantage would still remain, in the form of the PromiseBPP vs PromiseBQP and SampBPP vs SampBQP questions." 29 Nov, on the result he then could not name, which was the lattice paper: "No, it's not that. P=BQP plausibly would be an imminent danger to current cryptography (depending on the constants and exponent), and I already said it wasn't that." 30 Nov: "I was also hearing rumors about factoring and even P=BQP, which I didn't know to be valid, but which I took extremely seriously". 3 Dec: "I find it hard to understand why a proof of P=BQP wouldn't have been "unbundled" into P=BPP and BPP=BQP, both of which would be astounding results on their own, but which would presumably require totally different proofs. That detail alone makes me feel like something must've gotten mangled in transmission." 3 Dec: "I gave a 30% chance that BPP=BQP. And yes, if that were true, then depending on the overhead of the polynomial it would substantially dampen the interest in quantum computing". "Of course, whether the AI labs are currently sitting on a proof of BPP=BQP is a very different question from whether BPP=BQP is true."

Seen in search results and not opened, so not on the page as items: Cryptology ePrint 2026/3020 (24 Nov 2026, Liu, Zhang and Ren), a deterministic subexponential algorithm for discrete logarithms on elliptic curves, conditional on an OpenAI construction of October 2026; a factoring paper attributed to Google; and, from Aaronson's posts, a proof of the Generalized Riemann Hypothesis and a settling of the matrix multiplication exponent. These are for the update of 15 December. eprint.iacr.org is not reachable from here.

Confidence is set at 0.2. That is a guess at the chance the headline claim is true as stated, not a measurement. The chart's last month is now December 2026.

# Update of 9 December 2026: the rumour is denied, and what the labs did disclose (X3, X4)

X3, the P = BQP rumour added on 4 December, was denied by OpenAI that night. The entry now says so in its title; its confidence goes from 0.2 to 0.02, its ladder row no longer counts AI as necessary or as bearing on qubits, and it stays on the page as a record. X4 is new: the two labs' own statement of what they found.

| Item | Read at the source | Not read |
|---|---|---|
| X3 | Scott Aaronson, "BQP lives another day!", scottaaronson.blog/?p=10454, 5 Dec 2026 | Dan Roberts's post and Shkreli's reply on x.com |
| X4 | "Joint statement from Anthropic and OpenAI on recent advances in cryptography", anthropic.com/news/joint-statement-cryptography, 5 Dec 2026; "Joint statement on transition to post-quantum cryptography", anthropic.com/news/joint-statement-post-quantum-cryptography, 2 Dec 2026 | The NSA's release and guidance; the New York Times report; Nic Carter's posts; any technical account, since none is public |

Aaronson, 5 Dec: "Yesterday Martin Shkreli (the "pharma bro") posted on X that OpenAI was sitting on a proof of P=BQP, with astronomical constants. Apparently, Shkreli's announcement singlehandedly caused the valuations of quantum computing companies to go down by about a billion dollars (note that Shkreli is a short-seller of quantum computing companies)." "Last night, my friend Dan Roberts at OpenAI tweeted an explicit denial that OpenAI had any proof of P=BQP. Shkreli, in response, tweeted that he doesn't "even know what these letters or 'complexity classes' mean," and "woke up, got a phone call, and reported what [he] heard."" "Shkreli, by contrast, was wrong. The labs did not have any proof of P=BQP." He also restates the limit of the claim itself: "P=BQP wouldn't eliminate all superpolynomial quantum advantages, in particular for simulating quantum systems".

The joint statement of 5 Dec, in full apart from its last paragraph on testing: "In recent months, while testing unreleased models, researchers at Anthropic and OpenAI separately found weaknesses in some of the cryptography that protects the internet. The weaknesses are in the underlying mathematics and have always existed. These findings do not affect NIST's post-quantum standards and they aren't an immediate threat to the public. We promptly reported these weaknesses to the US government and have been working closely with them since then, including close consultation on what to disclose and when, while emphasizing the need to move responsibly and quickly. The government referred to these discoveries in its December 2 announcement. We strongly support the government's call to speed up the move to post-quantum cryptography—the new standards rely on different math principles that do not share the same weaknesses. These weaknesses are also unrelated to Anthropic's recent papers on lattice cryptography. AI is advancing quickly, and American labs are not the only research labs. We and everyone else can address these challenges by taking the steps the NSA has laid out. Anthropic and OpenAI are aggressively bringing forward the migration of our own systems from several years out to the first half of 2027, with critical systems finishing migration earlier." From the last paragraph: "We have restricted access to these findings, tightened security around our most capable models, and are not publishing our methods or exact discovery timelines."

The statement of 2 Dec on Anthropic's page names nine companies: Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI and Oracle. Aaronson's post of 3 Dec listed eight, without Meta; the entry of 4 December followed him and said eight.

The elliptic-curve reading rests on things not read here. Search summaries say the NSA's guidance tells operators to flag "elliptic curves other than P-384 or P-521", and that Filippo Valsorda infers a classical attack from it. A search engine's rendering of a post by Nic Carter of 8 Dec reads: "first direct confirmation (though via unnamed sources) that the NSA's warning concerns ECC. NYT also implies that it's a general ECC weakness, not just limited to curves like P256. also confirms it's a classical attack." Aaronson says "the new weaknesses almost certainly affect elliptic curve cryptography; whether they also affect RSA and Diffie-Hellman is less clear", and attributes it to "online sleuths".

X4's confidence of 0.8 is that weaknesses of some kind exist as the two labs and the government say. It is not confidence in the elliptic-curve reading, and nothing here measures how serious they are.

A post by Nic Carter of 9 Dec 2026, which the maintainer sent, could not be opened: x.com is not reachable from this environment. Nothing on the page rests on it.

# Addition later on 9 December 2026: Q17, and the Google paper Nic Carter pointed to

The maintainer sent a post by Nic Carter (x.com/nic_carter/status/2130578815994802293, 9 Dec 2026, 08:22 UTC). It was read through api.fxtwitter.com at the maintainer's direction. The post reports arXiv 2612.13694 and quotes its abstract.

That paper is by people at Google Quantum AI and is not an AI result, so it has no entry of its own. It rests on, and cites, AI-guided work on the circuits involved. One of those works was already here (Q8). Another is added as Q17, and the Google paper is described inside that entry.

| Source | Read | Not read |
|---|---|---|
| arXiv 2612.13694, Khattar, Zalcman, Ekerå, Babbush and Gidney, "Quantum attacks on elliptic curve cryptography within the block times of most cryptocurrencies", 8 Dec 2026, 21 pages | Abstract; the full text for its mentions of AI, its hardware assumptions, Table I and the conclusion | The derivations |
| arXiv 2609.09582 v2, "ECDSA.Fail: Open Autoresearch for Optimizing Elliptic-Curve Point Addition in Shor's Algorithm", 9 Sep 2026, 62 pages | Abstract; the full text searched for how agents were used | The results in detail; the leaderboard at ecdsa.fail |
| arXiv 2609.28882, its technical companion, 24 Sep 2026 | Abstract | The rest |
| arXiv 2609.05625, Häner et al., the circuit the Google paper takes its timing from | Abstract | The rest |
| doubleAI's "WarpSpeed" post, which the Google paper also cites as AI-guided | Nothing | The post; left off the page until it can be read |

Google paper, abstract: "We estimate that at most 13 quantumly networked machines or at most 37 classically networked machines are sufficient to cut the private-key recovery time down to ∼ 21 seconds on a fast-clock superconducting architecture for the secp256k1 elliptic curve group used by major cryptocurrencies. This increases the success probability of on-spend attacks in Bitcoin from ∼ 61% to ∼ 96% and, for the first time, brings the specter of on-spend attacks to Ethereum."

Google paper, on AI. Introduction: "Ongoing AI-guided circuit discovery efforts [15–19] continue to push point-addition and modular inversion gate counts even lower." References 15 to 19 are the ECDSA.Fail site and its two papers, doubleAI's post, and Gu, Kemeny, Yelin and Lukin (arXiv 2610.22367), which is item Q8. Section II: "our preliminary AI-assisted estimates indicate that n = 19 runs then suffice to reach ≥ 99% success probability in the classical post-processing, as opposed to the at most n = 37 runs that we report", and "since we have not yet done this by hand (only by using AI) and do not, as of yet, have a complete estimation framework available that we trust, we report the higher number of runs." Conclusion: "the on-spend attack latency tracks the runtime of one WPA directly, a quantity that has been steadily falling as better point-addition and modular inversion circuits have been found [14–19]."

Google paper, on hardware. Table I assumes "a fast-clock superconducting architecture (1 µs surface code cycle time, 10 µs reaction time, 15 µs per Toffoli) and the windowed point-addition circuit of Häner et al." at 1457 logical qubits per machine. Conclusion: "Quantum networking remains an unresolved technological challenge [85], especially for superconducting qubit architectures." On slower machines: a neutral-atom or ion-trap computer taking 2,100 seconds "would enable on-spend attacks against Bitcoin and Bitcoin Cash to succeed with probability exceeding 3%."

ECDSA.Fail paper, abstract: quoted in the item. Full text: "Contributors may edit circuits directly or delegate implementation and testing to coding agents." "Participants often assigned long-running objectives through persistence mechanisms such as Claude Code's /loop command and Codex's /goal command, allowing agents to conduct repeated propose–implement–evaluate cycles with limited supervision."

The ladder row for Q17 is a proposal for the author to confirm. It reaches none of James's steps.

# Addition of 12 December 2026: M18, a machine-checked proof of supersonic fracture

The maintainer sent the alphaXiv page for "Supersonic fracture proved from the interatomic potential" by Markus J. Buehler (MIT), dated 11 December 2026. It is filed under materials as M18, in the section for theory and simulation.

| Source | Read | Not read |
|---|---|---|
| alphaXiv page, www.alphaxiv.org/abs/2612.supersonic-fracture-interatomic-potential | The page and its overview | |
| The paper, 31 pages with its Supplementary Information | Abstract; introduction; the statements of Theorems 5 and 6; the discussion; the section "AI-assisted development"; the references for the earlier simulations | The proofs; the Supplementary Information in detail |
| Repository lamm-mit/multiscale-fracture-lean | The README | The Lean source. The library was not built here, so "no sorry, no added axioms" is taken from the paper and the README |

The paper is marked an alphaXiv exclusive. A search of arXiv found no copy.

Abstract: "Here we prove that this supersonic fracture follows from the interatomic potential alone. For a chain of atoms bonded to a substrate and governed by undamped Newtonian dynamics, with a bilinear potential that makes the bonds at the tip stiffer than the prestretched material behind it, we prove that a steady crack exists that moves faster than the sound speed of the stretched material behind the tip, and that its speed is limited instead by the sound speed of the stiff bonds at the tip." "The supersonic crack is then established in two independent ways, by a computer-assisted argument at the parameters of earlier molecular dynamics simulations and by an analytic Wiener–Hopf argument valid over a range of speeds and for every material scale. All results are theorems of a Lean 4 library, checked by the proof assistant with no unproved steps and no axioms beyond the standard ones."

On the AI: "The Lean development, the computer-assisted certificates and their generators, the numerical and MD scripts, and the first draft of the manuscript were produced by AI agents (Claude Fable 5.2 and Claude Opus 5.5, Anthropic) working under the direction of the author. The agents proposed proof strategies, wrote the Lean code and the certificate generators, ran the simulations and numerical checks, and drafted the text. The author set the scope and the standard of proof (no unproved step, no added axiom, no continuum result as a hypothesis of an atomistic theorem), chose among proof routes, and reviewed the results." Discussion: "the proofs reach a complexity and length that often exceed what a human can master in all details. AI agents change this: working under human direction, they explore the physics with simulations, propose conjectures, find proof strategies, and write and repair thousands of formal statements, while the proof checker guarantees that nothing incorrect enters the result".

On scope. Theorems 5 and 6 "are stated for the stiffness ratios k1/k0 = 1/4 and kp/k0 = 1/10". Theorem 6 covers "Mach 1.949 to 1.955 with respect to c1". Theorem 5 gives a crack at Mach 1.868237 and on the range Mach 1.86813 to 1.86830. "Comparisons with MD are numerical checks; they are never part of a proof." "The theorems confirm the supersonic cracks found in our molecular dynamics simulations two decades ago"; the references are the author's thesis of 2004 and his book of 2008. "In one dimension, the next steps are supersonic existence over the full supersonic range of speeds and for general stiffness ratios, and convergence from rest for the undamped chain."

The paper sets itself beside two results already on this page: "a Lean-checked proof of finite-time blowup of the three-dimensional Navier–Stokes equations with smooth forcing" (P8) and "a proof developed with Claude and checked in Lean, a proof of the Riemann hypothesis" (X2).

README: "A Lean 4 / Mathlib formalization of one-dimensional dynamic fracture, from an interatomic pair potential to crack initiation and crack speed". "4489 theorems, no `sorry`, no added axioms."

The ladder row for M18 is a proposal for the author to confirm. It reaches none of James's steps. "Necessary" is rated arguable: the author says formal proof at this size was not practical without the agents, and the effect and the Wiener–Hopf method are older human work.

# Addition later on 12 December 2026: X5 and X6, number theory from both labs in one week

The maintainer sent the 12 December entry of history.md in github.com/openai/math. That entry points back to a post of 7 December by Levent Alpöge, so both are added: X5 for the post, X6 for OpenAI's release. P9 (the catalogue) and X2 (the Riemann Hypothesis) each get a dated note.

| Source | Read | Not read |
|---|---|---|
| github.com/openai/math at commit 0a7d702ba, 12 Dec 2026 | README.md and history.md in full; the CONTENTS.md entries for families 382, 383 and 384; lean/docs/382.md, 383.md and 384.md; the Comparator statement and configuration for the Riemann results; the first pages of the papers on the extended Riemann hypothesis, abc and Schanuel's conjecture | The proofs. The other nine manuscripts. The Lean library was not built |
| Levent Alpöge's post, x.com/__alpoge__/status/2130080183470411888, 7 Dec 2026, read through api.fxtwitter.com | The whole post | Replies and quote posts |
| alpo.ge/statements_only.tar.gz | The file list; a count of theorems and placeholders | The statements in detail |
| Lean community blog and scottaaronson.blog, front pages on 12 Dec 2026 | Newest posts are of 9 Dec and 5 Dec; neither mentions these results | |
| Coverage of Alpöge's post | Search summaries only | The articles |
| B. Liu, arXiv 2612.00545, which OpenAI's paper cites as another AI-assisted proof for totally real and CM fields | Nothing | The paper; not on the page |

OpenAI, history.md, 12 Dec: "We have added a total of twelve new manuscripts." "Perhaps surprisingly, the Euclidean geometry of tensors developed into a theory of arithmetic tensor geometry that turned out to be useful for studying transcendence." "Three manuscripts give an explicit bound for integer triples in the abc conjecture, an effective form of Vojta's truncated height inequality for points of bounded degree with applications to strong Bombieri–Lang, and effective results on Zilber–Pink for mixed Shimura varieties." "For every number field, the nontrivial zeros of its Dedekind zeta function lie on the critical line. The case of the rational numbers gives the Riemann hypothesis." "N.B. on December 7, 2026, Levent Alpöge announced that he and a colleague had used Claude to obtain results on several of the problems treated here (family 383 and family 384) by sharing their formal problem statements in Lean. We wanted to share our own approach".

OpenAI, README: "This repository contains mathematical manuscripts and supporting proof artifacts produced by an unnamed internal OpenAI model." "The current catalogue contains 748 manuscripts organized into 379 families." "On average, each result used three hours of ChatGPT Pro thinking compute with that model. Over the course of the evaluation, the model was posed approximately 4,000 problems." "Some of the unformalized results could have issues."

OpenAI, the paper on the extended Riemann hypothesis, 145 pages: "our argument gives a new proof of the Riemann Hypothesis". "Alpöge announced a proof of the Generalized Riemann Hypothesis using Claude." "Alpöge later announced proofs by Claude of the ERH", "although the proofs have yet to appear." "The present work makes no claims of priority, insofar as this notion is applicable, although it was conducted independently of any knowledge about the proofs referred to in the announcement". "The nature of the argument is very different". "Our argument does not exclude poles on the critical line", said of Artin L-functions.

OpenAI, the paper on abc, 82 pages, Theorem A: c is at most the larger of rad(abc)^(1+ε) and tow6(10^15 N), where N = 1 + ⌈1/ε⌉ and tow is a tower of exponentials of 2. The page calls this a tower of six exponentials.

OpenAI, the Lean side. The Comparator file states the classical result with Mathlib's own definition: "This uses the `RiemannHypothesis` type from Mathlib". The configuration permits only the three standard axioms. lean/docs/382.md: "The Comparator statements do not cover the papers' general tensor bounds, adelic comparison of Hodge filtrations, monodromy theorem for period relations, or the Mumford–Tate conjecture for abelian varieties. They also do not state decidability of the real exponential field". lean/docs/383.md: "The finiteness statement does not give a bound for curves in terms of the genus and number field alone." The catalogue entry for family 383 says "the number of rational points is bounded in terms of the genus and the number field alone". A text search of the proof directories for abc, Vojta, Zilber–Pink, Schanuel and the Riemann results found no file containing `sorry` and no axiom declaration. That is a search, not a build.

Alpöge, 7 Dec: "a couple days after grh an anonymous-for-now colleague and i obtained the following heavily heavily using Claude. 1. abc (over number fields, uniform, optimal to first order, Szpiro, …) 2. effective Roth (subspace, …) 3. effective Mordell (Shafarevich, …) 4. Vojta (Bombieri-Lang, …) 5. effective Zilber-Pink for all mixed Shimura varieties 6. a plausible candidate notion of absolute shtuki 7. a new proof of erh, artin, dedekind" "8. [lots of corollaries further afield, e.g. Skolem decidability etc.]" "the key thing searched for and eventually found was the right definition, at which point everything was ready." "the first hard-fought proof of grh i expect to teach us lots, but i think this one will be the one of the two that lasts". "it'll be out soon."

Alpöge's archive holds 41 Lean files, 41 theorem declarations and 41 uses of `sorry`.

X5 is marked company-reported because the page has no closer label. It is a personal post, and search summaries say Anthropic has not commented.

Confidence. X5 is 0.5: nothing can be checked, and the same author's earlier proof was certified. X6 is 0.7: formal proofs are published and OpenAI's earlier Lean proofs passed outside checkers, but this one is a day old and was not built here.

The ladder rows for X5 and X6 are proposals for the author to confirm. Neither reaches any of James's steps.

Still for the update of 15 December: the other results in this repository that have no entry of their own, among them the matrix multiplication exponent, strongly polynomial linear programming, VP and VNP, the Exponential Time Hypothesis and the exotic four-spheres of 4 December.

# Update of 15 December 2026

The scheduled two-week update. It covers 30 November to 15 December, after the additions made on request on 4, 9 and 12 December. Eight items are new (Q18, Q19, Q20, M19, P18, P19, X7, X8) and eight carry a dated note (X1, X2, X4, X5, X6, P8, P9, Q12).

How the period was searched: ten arXiv API queries by field for 30 Nov to 15 Dec (222 distinct papers, read by title, 17 by abstract, 7 opened); Scott Aaronson's blog; anthropic.com/news; claymath.org/news; the repositories github.com/openai/math (commit d8a83e95f of 14 Dec) and github.com/anthropics/formal-math (commit 6bb031d of 2 Dec); and web searches by lab and field.

| Item | Read at the source | Not read |
|---|---|---|
| Q18 | arXiv 2612.22532 (Legg, 14 Dec, 52 pages): abstract, and the passages on the use of AI | The proofs and the physical premises; the Lean library was not built |
| Q19 | arXiv 2612.06857 (Hu and Zhang, 4 Dec, 6 pages): abstract, and the passages on the agent and its limits | The supplemental material; no distance was recomputed |
| Q20 | arXiv 2612.21178 (Bedaque and others, 13 Dec, 18 pages): abstract and the AI use disclosure | The results |
| M19 | arXiv 2612.12839 (Dong, Ran, Wei and others, 8 Dec, 25 pages): abstract and acknowledgments | The synthesis and cell data |
| P18 | arXiv 2612.17592 (Bassett, 10 Dec, 11 pages): abstract, and the passages on the models and the Lean verification | The proofs; the Lean development was not built |
| P19 | arXiv 2612.12980 (Pálsson, 8 Dec, 53 pages): abstract and the AI use disclosure | The proofs; the Lean development was not built |
| X7 | Nothing. eprint.iacr.org is blocked by this environment's network policy | Cryptology ePrint 2026/3020, 2026/3145 and 2026/3187, and Kaarelson's paper. The entry rests on search summaries of those pages and of coverage |
| X8 | README of github.com/anthropics/formal-math; history.md of github.com/openai/math; Aaronson's posts of 24 and 25 Nov | The papers and the Lean projects |
| X2, P8 | Clay Mathematics Institute, "Millennium Prize Problems Update", claymath.org/news/millennium-prize-problems-update, 4 Dec 2026, in full; arXiv 2612.04205, abstract | The Numberphile interview Clay links to |
| X4, X5, X6 | Aaronson, "Statement from Cryptographers", 15 Dec, and "The Superhuman Era in Quantum Computing Theory", 13 Dec; openai/math history.md entry of 14 Dec | Anthropic's usage policy page; the four manuscripts of 14 Dec; Aaronson's slides |
| Q12 | arXiv 2612.10644 (Bansal, Lovett and Sinha, 7 Dec), abstract | The paper; arXiv 2611.09773, which it credits for the lemma |
| X1 | arXiv 2612.20473 (Saarinen, 13 Dec), the first 900 characters of the abstract | The rest |

Passages. Q18: "The formal proofs, the numerical checks, and most of the analysis were produced by AI agents (Claude Opus 5.5 and Claude Fable 5.1, Anthropic) under the direction of the author and the agents also helped to draft and edit the text." "ChatGPT (Astra, OpenAI) was used for cross-checks." "Every step could in principle have been done before, but searching the literature for highly favourable values of each input and writing proofs of this length would have taken far longer, whereas the kernel allows proofs written by AI agents to be trusted without re-deriving them." "This raises the question of what a topological qubit, if realised, would actually gain compared with the conventional qubits that are already widely utilised in current quantum computers."

Q19: "The agent (gpt-6.2-astra at extra-high reasoning effort) operates in a sandbox with only three tools". "Here, other language-model agents produced the Lean statements, proofs, and checkers after the search runs."

P18: "The 200k line Lean formalisation was created by GPT-6.2 Astra and was subjected to extensive internal verification and independent adversarial audits using Astra and Claude (both Fable 5.2 and Opus 5.5)."

P19: "The systems were OpenAI GPT-6.2 (configurations Sol and Astra, through Codex), Google Gemini 4 (configurations Neon and Carbon, through Antigravity) and Anthropic Claude Opus 5.5 (through Claude Code). The correctness of the theorems does not depend on trust in these systems". The first draft of P19's title said the upper bound had not improved in 47 years. The abstract says only that upper bounds stayed above the ion-sphere value for 47 years, and the title was corrected before publication.

X8, Anthropic's README: "which refutes the Exponential Time Hypothesis (Claude, paper in the folder)"; "so VP ≠ VNP and VNP is not contained in the closure of VP (Claude, paper in the folder)". Aaronson, 24 Nov: "hot on the heels of its proof of the Generalized Riemann Hypothesis, Anthropic released a proof of Valiant's VP≠VNP conjecture—a central algebraic analogue of the P≠NP conjecture". He also writes that he had lowered his confidence in P≠NP "from 97% to 95% in light of OpenAI's and Anthropic's recent refutation of the Exponential Time Hypothesis". This settles the note of 12 December about results in OpenAI's repository with no entry of their own: the two complexity results get X8, and the matrix multiplication exponent, linear programming and the exotic four-spheres stay described under P9, because the rule admits mathematics only where it bears on physics, quantum computing, cryptography or a Millennium Prize problem.

Aaronson, 13 Dec, on quantum computing theory: he lists "longstanding open problems of quantum computing theory that were recently solved (such as QMA=QMA1, or the oracle separation between QMA and QMA(2))", the Unitary Synthesis Problem and "the 2D area law". Unitary synthesis and the area law are families 283 and 265 of OpenAI's catalogue (P9). The two QMA results were not traced to a source and are not on the page.

Seen and left off. arXiv 2612.04720: a Lean formalization of Hou, Wang and Yang's non-uniqueness proof for unforced Navier–Stokes, with Claude Code and ChatGPT assisting; the proof is the people's. arXiv 2612.20052: one author's agent harness for a Google circuit competition, a 6.6% gain. arXiv 2612.21475: a physics paper that uses the Riemann Hypothesis as a theorem. arXiv 2612.07261: an agent draws standard cells for an open 130 nm process; the abstract read does not say anything was fabricated. Anthropic's formal-math also holds a negative answer to the invariant subspace problem on Hilbert space, and a formalization of a 3SUM result; pure analysis and a human paper. The Google factoring paper and doubleAI's "WarpSpeed" post, carried over from 4 and 9 December, were not found.

Open threads not re-checked this time. P10 and P14: api.github.com now refuses repositories that are not attached to the session, and the two repositories were not cloned. M7, M10, M12, P12, P13, P15, Q8, Q10, Q11: nothing new turned up in the searches, and no source was re-read. James O'Beirne: a web search found nothing new from him on quantum computing; x.com cannot be searched from here.

Blocked hosts: eprint.iacr.org and x.com. openai.com refuses automated readers.

X7 is not labelled as driven by a language model: the algorithms are people's, and the model's part is the construction they assume.

Confidence. X7 is 0.3 because nothing was opened and one of its papers is disputed. M19 is 0.6: a preprint with its own baseline. The others are 0.6 to 0.7: preprints with formal proofs published, none built here.

The ladder rows for the eight new items are proposals for the author to confirm. M19 is the only one that touches matter. None reaches step 2 or step 3.

# Addition of 22 December 2026: X9 and X10, Anthropic's crypto-notes

The maintainer sent the notes folder of github.com/anthropics/crypto-notes. The repository has one commit, "Initial release", of 22 December 2026, and 223 folders: a readme, 222 notes signed "By Claude.", among them an index (000017) and a note relating the notes' security games to an outside Lean library (000222). Two items are added. X9 is the applied work, notes 000001 to 000016 and 000222. X10 is the theory, notes 000017 to 000221, which the index counts as running from 000018 to 000221, 204 notes. Q12 and X4 each get a dated note.

| Source | Read | Not read |
|---|---|---|
| github.com/anthropics/crypto-notes at commit a9d52cd52, 22 Dec 2026 | README.md; notes/000000-readme; the opening pages of notes 000001, 000002, 000003, 000007, 000010, 000011, 000012, 000014, 000015 and 000222; in note 000011 also the opening of chapters 1 and 3 and the reference list; the index note 000017 (README, and the opening sections of encryption.md, cryptography.md and mathematics.md); the opening pages of notes 000020, 000081, 000086, 000087, 000094, 000095, 000139, 000140, 000220 and 000221; tools/README.md | Every paper and proof. The other notes, known only by their one-line entries in the index. No code was built or run, no Lean project was built, and none of the repository's check scripts was run |
| The Bitcoin proposal that note 000011 reviews, delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338 | Nothing; the host is not reachable from here | The proposal and its thread. It is described on the page only as the note describes it |
| The NSA advisory of December 2026 that note 000002 cites | Nothing | The advisory |
| Reactions to the release | Nothing; none was searched for | |

Counts made on the clone: 139,373 Lean files; each of the sixteen folders 000001 to 000016 holds Lean files and code.

The repository's README: "This repo contains rough notes and working ideas related to cryptography research. Unless otherwise specified, these notes are presented “as is”, without warranty of any kind." "Pull requests and issues will not be accepted."

Note 000007: "We implement ML-DSA-44, -65 and -87 (FIPS 204) and give a security proof in Lean that is stated for the bytes of the x86-64 and AArch64 binaries."

Note 000003: "In back-to-back calls on ten server cores, the median speedup over the fastest of 25 other libraries is around 1.5 when each call starts from a key in its standard encoding."

Note 000002: "On five recent server cores with AVX-512 IFMA, ECDH in the C implementation is 3.4 to 5.3 times as fast as in AWS-LC." It also says that the NSA's advisory "names curves other than these two, for ECDH and ECDSA, among the algorithms not approved in CNSA 2.0 or 1.0".

Note 000001: "We cover published schemes and 35 fully worked-out designs, with specifications, proofs, Rust implementations and benchmarks, as well as lower bounds and open problems."

Note 000014: "It covers 88 documents: 31 publications of NIST, 55 RFCs (CFRG's among them), SEC 1 and the part of X.690 that keys need."

Note 000012: "This note is not a proposal for Zcash." "We try hashes and lattices at each job that curves do there, and then assemble the parts into twelve experimental ledgers, each starting from an empty chain."

Note 000011: "Antoine Poinsot and nine collaborators have proposed a new kind of Bitcoin output. This note asks what it takes for the design's mechanisms to do what the authors intend." "An *ECC leaf* is for everyday use, with small signatures on the elliptic curve P-521. A *PQC leaf* is the backup. It uses SHRINCS, a post-quantum scheme built from SHA-256." "So as long as hybrids are permanent, the Tripwire is in effect optional." "The signers are written for experiments, are not constant-time and do not clear secrets." The note does not say whether the design answers the prospect of a quantum computer or the weakness of X4, and the page does not say either.

Index note 000017: "Does public-key encryption need a hard problem with an algebraic trapdoor, or two secrets that commute? These notes show that it needs neither." Its cryptography page: "The results are theoretical, and many hold only in an ideal model or at very large sizes." Its encryption page: "Most of the resulting schemes are much too big to run." Its complexity page: "All four are also proved in Lean. So are the other notes, in full or for the most part, and the README in each `lean` folder says how far."

Note 000139: "Kolmogorov is said to have conjectured that everything in P can be computed with a linear number of gates. The conjecture is false." The theorem is that for some c > 0 a problem in P needs more than n (log n)^c gates for all large n. "It holds for quantum circuits too, and it has been proved in Lean." "Daniel Weis and others observed that OpenAI's recent work on the exponent of matrix multiplication implies a bound of the same form for Boolean circuits on a different problem." "The proof here was found independently of that work." The index: "Being only slightly more than linear, the bound leaves P versus NP as open as ever."

Note 000020: "We prove, assuming nothing, that some public-key encryption scheme is harder to break than to use." "The gap we get is far too small to protect anything. It is of interest because it can be proved." The index: "The gap grows much too slowly to protect anything, and it vanishes on a computer with random-access memory."

Note 000095: "As far as exponents go, the lesson of this bound is that a table and Grover's search are the best use of any amount of memory, and that a quantum computer with little memory has no advantage whatsoever." The index: "For a hash of 256 bits, our bound falls well short of showing this."

Note 000094, as the index puts it: "if its permutation is random, the sponge passes for a random hash up to 2^167 queries at the size of SHA3-256, against 2^171 for the known attack" (exponents written inline here).

Note 000081: "Our protocol has Alice and Bob send one message each and work for time about n. We prove that if the hash is a random function, every quantum eavesdropper must query it about n² times."

Note 000140: "We prove their conjecture in about four pages, and we bring the number of queries down from the T^6 of Huffstutler, Miloschewsky and Podder and of Bansal, Lovett and Sinha to T^5. Turturean has also recently proved that they are right, by the same main steps. Our proof was found independently. The proof and the simulation have been checked in Lean." (exponents written inline here). This is the dated note on Q12.

Note 000220: "Berta, Fanizza and Fraser have announced such an inequality on only five systems, a stronger result; our proof was found independently of theirs."

Labels. Both items are `preprint`: a company's own repository with papers, as X8 was. X9 is `quantum: false`, since post-quantum cryptography runs on ordinary computers, as X1 and X4 are. X10 is `quantum: true`, since a good part of it is about quantum circuits, queries and attackers.

Confidence. Both are 0.6. Formal proofs and code are published, and Scott Aaronson took Anthropic's earlier Lean release seriously (Q11), but this release is hours old, nothing was built here, and only opening pages were read.

Ratings, for the author to confirm. Neither item reaches any of James's steps. X9 is rated arguable on necessity: specialists write and verify such code already. X10 is rated necessary, as the other mathematical results by models are (X6, X8, Q12).

Not given entries of their own: the individual theory notes stay inside X10, among them the four-sphere result of note 000142 (P9 has OpenAI's exotic four-spheres, a different result) and the algorithms of notes 000178 and 000182. The site's secp256k1 page was not touched; note 000011 bears on it, since the proposed Bitcoin design moves everyday signing to P-521.

# Addition of 23 December 2026: M20, M21, P20 and P21, OpenAI's Voyager program and GPT-Ada

The maintainer sent a summary of OpenAI's nine-post thread of 21 December with a link to each post. The thread announces a program called Voyager and a model called GPT-Ada, offered to chosen partners. Four items are added: M20 (a robot), M21 (hardware designed in simulation), P20 and P21 (the two physics preprints the thread links). M10 and M11 each get a dated note, because OpenAI's site now opens from here and their posts could be read for the first time.

| Source | Read | Not read |
|---|---|---|
| The nine posts, x.com/OpenAI/status/2135014448427565210 to …2135014464370151864, 21 Dec 2026, through api.fxtwitter.com | The text of all nine | The six videos; replies |
| openai.com/index/voyager | The whole text, and the numbers behind its charts, which sit in the page source | The videos and the interactive tour of the JavaScript engine |
| openai.com/index/gpt-ada-physics | The whole text | |
| arXiv 2612.30255, De Luca, Silverstein and Torroba, 18 Dec 2026, 111 pages | The abstract, the contents, the introduction, section 1.2 on the role of AI, the opening of section 6, the acknowledgements | Sections 2 to 5 and the appendices. The code at github.com/gbdl/ds-frontier and the Lean files |
| arXiv 2612.33953, Craig, 21 Dec 2026, 11 pages and 213 of supplement | The abstract, the opening, the start of the practical construction, the conclusions, the AI use disclosure, the reference list | The argument and the supplement. The Lean formalization it cites as reference 25 |
| openai.com/index/advancing-chip-design-with-our-models (M10) | The whole text | The charts |
| openai.com/index/accelerating-engineering-for-the-physical-world (M11) | The text | |
| openai.com/index/mazda-openai-automotive-design-astra | The whole text | |
| OpenAI's system card, deploymentsafety.openai.com/gpt-ada | Nothing; the host is not reachable from here | |
| cdn.openai.com, where OpenAI hosts its copy of Craig's paper | Nothing; the host is not reachable from here. The paper was found on arXiv instead | |
| gdpx.semianalysis.com, Diode's PCB Gym, Higgsfield's benchmark, github.com/openai/jillclimb, the game development post | Nothing | |
| Reactions to the announcement, and anything from the partners beyond the quotations in OpenAI's post | Nothing; none was searched for | |

The thread, post 1: "OpenAI Voyager, giving companies and researchers access to the next major leaps in AI capabilities". "The first model in this program is GPT-Ada." Its list of areas: chip design, kernel optimization, software engineering, animation and game development, physical engineering, forecasting and quantitative research, cosmology, particle physics. Post 9: "Access to OpenAI Voyager will depend on the problems organizations are looking to solve and the capabilities they need."

M20, the robot. Post 5: "GPT-Ada controlled a robot doing household and manufacturing tasks." "We were surprised at how well it handled tasks and objects it had never seen during training." The Voyager page: "Our internal benchmarks test how well models can control a robot across the same 50 tasks, from opening a padlock with a key to sorting blocks on a moving conveyor belt. GPT-Ada outperformed earlier OpenAI models both in the real world and in simulation." "The video condenses approximately 73 minutes across four sessions into 58 seconds. The total time includes interruptions due to connectivity issues." "In one passage, the robot went from missing 12 of 59 notes to playing all 59 correctly in less than 20 minutes." "Soon, Voyager models will help scientists design and carry out experiments from start to finish." "We're still in the early days of understanding how the model's capabilities will translate to robotics." The charts, from the page source. Internal Robotics Benchmark (real world), mean reward against generated tokens: GPT-Ada 0.23, 0.56 and 0.79 at three budgets; GPT-6.3 Astra up to 0.51; GPT-6.2 Astra up to 0.58; GPT-6 Astra up to 0.31. Internal Robotics Benchmark (simulation): GPT-Ada 83.1 on OpenAI's own harness and 69.1 on the Open-RUA harness, where Gemini 4 Neon scores 39.5. BEHAVIOR-1K 2026 (simulation), full-task success rate: GPT-Ada 0.608, The North Star (Huawei Noah EAI Team) 0.482, IF1001 (Intellifusion) 0.412, GPT-6.3 Astra 0.404, Cyber (Xiaomi Robotics) 0.396. RoboColiseum II (simulation): GPT-Ada 58.4, HexaShell with GPT-6.2 Astra and practice rounds 54.1, Gemini 4 Neon 24.4, Claude Fable 5.2 18.3, Claude Opus 5.5 11.8; its caption says "Results reflect both the model and the software used to control the robot" and that the models ran on different control software. On the real robot there is no comparison with any other lab's system, and the page does not say what a reward of 1 means.

M21, the processor core. The Voyager page: "we gave GPT-Ada a written specification and asked it to design a significantly more complex, high-performance 64-bit RISC-V CPU core from scratch. The goal was to outperform an out-of-order RISC-V reference core while staying within a fixed limit on chip area." "To verify that each core worked as intended, we compared behavior in simulation against Spike, a RISC-V reference simulator. At maximum reasoning effort, 90% of designs from our model met all three criteria, outperforming the reference core on every held-out workload." "To estimate throughput, measured in instructions per second, we multiplied the number of instructions each design completed per clock cycle in simulation by its estimated maximum clock speed. Our model's passing designs achieved an average estimated throughput of 5.0× that of the reference core. By comparison, GPT-6.3 Astra's passing designs averaged 2.1×, while GPT-6.2 Astra's averaged 1.6×." Alex Starr of AMD: "GPT-Ada through Voyager has demonstrated abilities on complex silicon design tasks that, for us, have not been possible with previous models. This inflection point in AI-driven design has arrived faster than anticipated". On SemiAnalysis's chip design benchmark the page gives GPT-Ada 37.1 and Claude Fable 5.2 15.6; the benchmark was not read and the scores are not on the page. Physical engineering, same page: "With Mazda, a candidate model for Voyager identified a design that reduced CX-5 simulated drag by 9.3%." "On the hardest problems in Diode's PCB Gym benchmark, which tests circuit board placement and routing, GPT-Ada achieved the highest score to date, more than double that of competitor frontier models." "GPT-Ada designed a laptop from scratch, bringing together the motherboard, battery, cooling system, and case in a single 3D design." The charts: Diode PCB Gym (hard layouts), mean layout score out of 100: GPT-Ada 62.6, GPT-6.3 Astra 33.1, GPT-6.2 Astra 30.6, Claude Fable 5.2 24.5, Gemini 4 Neon 11. Internal physical engineering eval, mean task score out of 100, GPT-Ada then GPT-6.3 Astra: circuit board layout 45.5 and 23.6; fluid and structural design 36.3 and 31.5; physics prediction 28.2 and 19.9; FreeCAD design 17.7 and 13.1; equipment design 5.5 and 3.3. The throughput chart puts GPT-Ada's 5.0× at about 965,000 weighted tokens per design.

The Mazda post, read for M21's caveat: "After dozens of iterations, Astra found a design that, in simulation, absorbed nearly twice as much energy as the rectangular blank". "Mazda then used STAR-CCM+ to run higher-fidelity simulations of how air flowed around the entire car over time. The improvement at the nose held up, but, unexpectedly, total drag on the vehicle increased." The 9.3% figure is from four teams of four agents on "a 2017 Mazda CX-5", by "a longer OpenFOAM simulation". Everything in that post is simulation. It has no entry of its own.

P20. The abstract: "We present an explicit de Sitter model in M theory developed with a frontier OpenAI model. It incorporates key contributions to the human literature from multiple research groups, put together cleanly in a novel way by AI." Section 1.2: "An initial prompt requested a physically rigorous explicit de Sitter model from an OpenAI model that has reliably generated highly significant mathematics and theoretical computer science results." "Among the responses was a variant of the present construction, with twist N = 24." "The AI model described its stability result as conditional, with an exposition that was difficult for the authors to parse directly." "We verified the main stabilization mechanism. What remained unclear to us was how to justify the quantitative bounds on which the stability argument depended." "In a further run, a closely related internal model independently checked the argument, confirmed stability under those assumptions, and obtained the tighter estimate of the energy corrections used in Sec. 5.5." "In particular, we manually reproduced the calculations in Sec. 4 using Mathematica. The Lean formalization of the gauge bundle calculation was AI-generated". "In this loose sense, the example illustrates the possibility of generating genuinely new research within the “convex hull” of existing human output. This observation of course places no limit on the creativity of AI models beyond that." The introduction: "The degree of control is numerical rather than parametric." Section 6: "There is a basic difficulty in combining straightforward de Sitter stabilization such as the present model with realistic particle phenomenology". The paper does not name GPT-Ada; OpenAI's physics page does. The sentence on the page that string theorists have argued for about two decades over whether the theory allows such a universe is background, not from the paper.

P21. The abstract: "We present a Hamiltonian lattice formulation of chiral gauge theories in 3+1 dimensions whose mirror fermions are gapped by a pairing field that preserves the gauge symmetry." "The first realization provides a rigorous proof of principle, while the second suggests realistic prospects for simulation." The body: "To see why our proof of principle is so impractical, consider the three-fermion state we used to test handedness." "While these tests are by no means comprehensive, they give us confidence that our approach may be relevant to studying chiral gauge theories in real time on lattices of practical size." The disclosure: "The results in this manuscript were obtained with the extensive assistance of GPT-Ada, the first model in the OpenAI Voyager program. AI-derived results were validated through a combination of analytic and numerical work. The main manuscript was primarily human-written and AI-edited, while the supplement was primarily AI-written and human-edited." The author's affiliations are the Kavli Institute for Theoretical Physics and the Department of Physics at UC Santa Barbara, and OpenAI. OpenAI's physics page: "GPT-Ada produced a proof that this could be done in principle while keeping the unwanted partners out of the calculation at low energies. Craig then worked with OpenAI models to put the method into practice." "This advance could help physicists study the full real-time dynamics of the Standard Model on classical and quantum computers." A search of the paper's text finds no mention of quantum computers or quantum simulation, so the item is `quantum: false` and the ladder row says whose sentence it is. One figure was left off the page because the extracted text does not settle it: the number of lattice sites per side that the rigorous version needs reads "1045", which may be ten to the forty-fifth power.

M10, dated note. The post: "Across the broader Jalapeño design effort, the team estimates that model proposed changes reduced standard-cell area by about 13% in the vector unit and 10% in the matrix unit. These optimizations were silicon proven during Jalapeño's silicon bring-up." "We have partnered with AMD on PPA improvements and seen up to 14% improvement relative to heavily optimized baselines on the flagship GPU IP." "This represents roughly a year of progress achieved in less than 5 months". "AMD has already included some of these changes in a recent design it sent for manufacturing, and added others to its production design files for use in future versions." "AMD also verified single-digit percentage gains in PPA across key blocks of its upcoming next-generation flagship CPU using designs written by our model." The post is dated November 18, 2026, as the entry had it from coverage. The multiplier, dot-product and accumulator percentages that the entry takes from coverage of the Hot Chips talk do not appear in the post. M10 stays at confidence 0.5 and necessity arguable; both can be revisited at the next update now that the source is readable.

M11, dated note. The post: "Two team members designed this test device with Astra in under a week while working on it as a side project. A contract manufacturer built a small batch of prototypes in under a month." "Getting the device ready for manufacturing still required several rounds of review and iteration. Astra did not consistently account for the manufacturer's production limits, tolerances, or details required for assembly."

Labels. M20 and M21 are `company-reported`. P20 and P21 are `preprint`. M20 has the new domain `robotics`, which the page draws with the same marker as materials and electronics.

Confidence. M20 is 0.6: read at the source, but a launch post whose real-robot numbers come from OpenAI's own benchmark. M21 is 0.5: simulation only, estimated speeds, no files. P20 and P21 are 0.6: named physicists and full papers, days old, physics not read here.

Ratings, for the author to confirm. M20 reaches step 1 and stops there: necessity is rated arguable, as for M17 and P11, since a person or a purpose-built robot does each task. It is rated an early sign. M21 does not reach step 1. P20 and P21 are theory; both are rated necessary, since each paper credits the model with the construction or the proof.

Left off the page, from the same announcement. The GPU kernel results ("a team of agents using GPT-Ada increased throughput for GPT-6.3 Astra in Codex by more than 30% at comparable latency"; "could cut a $100 million hardware bill to as little as $28 million for the same traffic") and the JavaScript engine jillclimb are software. The Blender scene, the two games and the forecasting backtest are outside the page's subject. OpenAI's safety note says GPT-Ada "meets the Critical threshold for cybersecurity and the High thresholds for biological and chemical capabilities and AI self-improvement under our Preparedness Framework".

Open threads from this addition. Outside reaction to both preprints, P20 above all, where string theorists disagree about de Sitter space. Any paper, numbers or partner report on the robot. Whether the processor core's files are released or the core is fabricated. A November post on OpenAI's science blog about Craig's earlier lattice work with GPT-6 Astra, which has no entry. And since openai.com now opens from here, the other entries that rest on press coverage of OpenAI posts can be re-read at the source.

Still open from earlier sections. The list of 15 December stands. From 22 December: outside reaction to crypto-notes (X9, X10), the Delving Bitcoin proposal that note 000011 reviews, and whether anyone checks the circuit bound of note 000139. The page's chart runs to December 2026 and needs its months extended in build/template.html for January 2027.

# Note of 23 December 2026: Anthropic's Claude Conjectures, read and left off

The maintainer sent anthropic.com/conjectures. It is biology, so it has no entry and the page is unchanged.

| Source | Read | Not read |
|---|---|---|
| anthropic.com/conjectures, "Introducing Claude Conjectures", published 17 Dec 2026 and updated 18 Dec | The whole text | |
| The catalog, conjectures.claude.com | Nothing; the host is not on this environment's allowed list and was not tried | The several hundred conjectures and their evidence |
| The preprint with Anthropic's own lab tests, biorxiv.org/content/10.64898/2026.12.17.774882v1 | Nothing; the host is not on this environment's allowed list and was not tried | The preprint |

What it is. "Over the past two months, our molecular biology team has worked with teams of Claude agents to make tens of thousands of candidate discoveries. The agents analyzed publicly available genomics data, using existing techniques and new ones developed with our team." "We ran teams of thousands of Claude agents across publicly available data on genomes and protein structures." Several hundred are published as a catalog, with a grant program "providing up to $100 million in funding for scientists to pursue these conjectures". One method is called genome gazing: "We provide Claude with up to 64,000 letters of raw DNA from public databases and ask it to identify noteworthy patterns without using any specialist software."

What is tested. "We use the term conjectures to mean statements that are supported by strong evidence, but that haven't been confirmed by experiment." "We've also begun testing some of the conjectures in our own lab. We have preliminary evidence supporting four of them", among them a family of RNA-guided enzymes that cut DNA, which Anthropic names FRIDGE. "Some will undoubtedly prove false; others may already be known to scientists."

Why it is left off. James, 2 June 2025, in the exchange shown on the page: "But I was definitely thinking of physical things that are along (or closely related to) the critical path of quantum, not e.g. some ACTG pattern hacking that results in some new pharma research paper." Reading patterns out of raw DNA is the thing he named. The earlier biology results were left off on the same ground (vault particles, AlphaGenome 2, protein design with GPT-6).

If the author wants it on the page all the same: it would be one item, `company-reported`, opening "Not verified here:". On Anthropic's four lab tests it would reach step 1 and raise that count from 17 to 18, with a result James excluded in advance.

Its bearing on the bet is by analogy only. It shows a method: many agents search public data, propose candidates by the thousand, and a lab tests the best. The page's M5 (Lila) and M19 are the nearest things to that in materials.

# Addition of 23 December 2026: the secp256k1 page tracks the attacks published since the bet

The Gwart page (tungsten.bet/secp256k1, data in `data/open.json` under `progress`) gets a section "Since the bet": where things stand, a chart of the leading term of each published L[1/2] attack at 256 bits against the bet's 90 bits, each result with its claim, cost, status, caveat and sources, and what was public before 10 December. The leading term is computed in `build/assemble.py` as c · √(ln q · ln ln q) / ln 2 at q = 2^256, about 43.7 × c bits, with the o(1) dropped: √12 gives 151.5 (Miller: "a bare 2^151"), √6 gives 107.1 (Miller: "2^107 leading"), 2 gives 87.5 (Sanso: "2^(304 + 87)").

| Source | Read | Not read |
|---|---|---|
| hexagonmath.org/2612.02490v1 (Kaiyi Zhang, v1 15 Dec 2026) | The HTML page: abstract, provenance, author comments | The PDF (served compressed, not readable here), so no page of the body |
| github.com/kzoacn/math, README and issue #5 | The README's table and review note; issue #5 and its replies to 18 Dec | The Lean releases; nothing was built |
| hexagonmath.org/2612.03048v1 (Eike Kiltz, v1 16 Dec 2026) | The HTML page: abstract, provenance, references | The PDF |
| github.com/raullenchai/open-research, folder secp256k1-lhalf (Chai and Fan, 16 Dec) | The README | The paper PDF; the verification script was not run |
| github.com/panuhorsmalahti/ecdlp-cm-lhalf-improvements | The README | NOTE.md |
| github.com/daedalus/kzoacn-math-verification | The README | The scripts |
| x.com/paulmillr/status/2132996184528531848 (16 Dec 00:28 UTC) | The post, through api.fxtwitter.com | |
| x.com/asanso/status/2133564920021020885 (17 Dec 14:08 UTC) | The post, through api.fxtwitter.com | The algorithm, which is not public |
| x.com/drakefjustin/status/2128545577956782355 (3 Dec 17:43 UTC) | The post, through api.fxtwitter.com | |
| unchainedcrypto.com, 17 Dec, on Drake's webinar of 16 Dec | The article | The webinar itself (youtube.com/watch?v=wou8PLzIN0M) |

Added the same day from screenshots the maintainer sent of three posts: Kiltz, 16 Dec, "Joint with GPT Astra 6.3. No practical implications (huge constants)."; Kiltz, 17 Dec, sharing Jacob Sussman's Lean 4 formalization; David Burkett, 16 Dec, getting "Zhang's method down to L[1/2,2]" with an AI agent, quoted by Tim Ruffing. Their status links, found afterwards and each read through api.fxtwitter.com with text and time matching the screenshots: x.com/crypto_theory/status/2133297832375541942 (16 Dec 20:26:52 UTC), x.com/crypto_theory/status/2133612764912578988 (17 Dec 17:18:18 UTC, a reply to the first), x.com/DavidBurkett38/status/2133289882092990630 (16 Dec 19:55:17 UTC, quoting his own earlier status 2133203612411072616), and x.com/real_or_random/status/2133311924037386407 (16 Dec 21:22:52 UTC, a reply to Kiltz whose only text is a link to Burkett's post). github.com/jacobalansussman/ec-dlog-lhalf2-lean (created 17 Dec 2026, last pushed 18 Dec) was read through its README only, not built: its end-to-end Theorem 1.1 takes a `FourfoldSumBridge` structure as a hypothesis for the abelian-scheme and genus-4 Siegel steps, and its Theorem E claims the idealized floor at 256 bits exceeds 135 bits.

Settled: Kiltz's post and Sanso's both name GPT Astra 6.3; Kiltz's Hexagon page declares OpenAI Codex 6.3. Both are given on the page. No post by Drake between 15 and 23 December was found, by search or by Grok; his remarks of 16 December are from Unchained's report only.

Peter Rizun's section gets the same results measured on his terms (`side.progress` in `data/open.json`): routes 5(a) and 5(b) and the limits of his first page, against the figures above. The 192-bit leading term (2^73.6 at c = 2) is computed the same way as the 256-bit ones. The toy-curve sizes are from the README of Sussman's repository ("mod 211", "F_277"). Whether the stake and arbiter of Peter's bet were settled after 12 Dec was not checked.
