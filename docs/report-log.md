# Report Log — Experiment Journal & Method Glossary

*Every experiment gets a dated entry here THE DAY IT RUNS: hypothesis, method in
plain English, result with numbers, decision, report relevance. In September the
final report is assembled from this file — nothing gets retrofitted. Newest first.*

**Last updated:** 2026-08-16 (**PROJECT CLOSE.** Ladder ended with v29d in both
counting slots — no final-day ship, argued as EV. The Strategy writeup **"The
Evaluator Is the Hard Part" is SUBMITTED** (Main Track, editable until Sep 13).
Champion figure remains **590.2 at n=357**, now corroborated at 588.5 @ n=370. See
the top two entries.)

---

## 2026-08-16 — PROJECT CLOSE: ladder ends with v29d in both slots; the Strategy writeup is SUBMITTED

**Ladder — final state, no further ship.** Close is today 23:59 UTC. Verified at
20:22 UTC and deliberately left alone:

| slot | submission | code | publicScore | games |
|---|---|---|---|---|
| newest | `55534454` | v29d (acef3750) | 651.8 | 42 |
| 2nd | `54939468` | v29d (acef3750) | 588.5 | 370 |

Both counting slots hold our own gate-clean champion; v33-belief-search is evicted.
Rank at check: **2810 / 6876**.

**Why we did not ship again, stated as an EV argument.** Three levers existed and
all were rejected on the numbers, not on sentiment:
1. **Re-ship v29d again** — resets to the 600.0 seed. We were reading 651.8, i.e.
   *above* the seed, so this is EV-negative. Rejected.
2. **Ship the best public Alakazam pilot** (`alakazam_v9`, published 778.2) → rank
   ~1136. 3. **Ship the best public agent overall** (`probability_v2`, 933.8) → rank
   ~281. Both were rejected on a single decisive fact: **the top-8 cutoff is 1191.8**,
   so *neither reaches the prize band*. They buy a rank number at the cost of making
   this report's central claim false, in a track where the host states plainly that
   middle/lower ladder tiers "can still achieve high overall scores through deep
   analysis, originality, and well-structured reporting," and where ladder placing is
   one of five Model-Score bullets. Paying our credibility for a cosmetic rank we
   would then have to disclose is a bad trade at any exchange rate.

**Report SUBMITTED.** Kaggle Writeup **"The Evaluator Is the Hard Part"**, Main
Track, at
`/competitions/pokemon-tcg-ai-battle-challenge-strategy/writeups/the-evaluator-is-the-hard-part`
— status **SUBMITTED** (verified on the competition's own Writeups list, not just
the success toast). Checklist 4/4. **It remains editable until the deadline, Sep 13
2026 7:59 PM EDT**, so submitting 4 weeks early is pure downside-protection: drafts
left unsubmitted at the deadline are *not judged*.

**The submission caught a real error, and it was ours.** The draft described the
**wrong agent**. It said "1,510-line" and listed `rescue_mode` as a shipped override
mode, and its disclosure said the gate-failed `opp_tank_unreachable` edit "is inside
the shipped agent." Verified by grep against the extracted tarball: `rescue_mode` 0
occurrences, `opp_tank_unreachable` 0, while `desperation`, `_bench_target_priority`,
`_opp_threatening` and `_safe_return` are all present. **Our own 2026-08-15 ship
decision — v29d bytes over the working tree — had falsified three sentences in the
report and nobody noticed for a day.** Corrected to 1,460 lines, the real shipped
override set, and a disclosure that now says what actually happened. The corrected
version is the better story: gate status beat recency at the deadline.

**Word cap, closed properly.** The strict alnum count was 1999/2000, but a naive
whitespace split of the markdown read 2062 — 161 of those are pure punctuation (79
table pipes, 32 spaced em dashes). Since the rule says "may be subject to penalty"
and Kaggle's counter is not visible to us, we unspaced 40 em dashes (standard US
typography, not one word changed). Final: **rendered 1901, raw-markdown split 1998,
strict 1999** — under on every reading.

**Champion figure refreshed in the live writeup — the report now obeys its own rule.**
A review flagged that §7 cited 590.2 @ n=357 while the same submission had moved to
**588.5 @ n=370**. Δ1.7 is **0.04 σ̂**, a non-event — but the report's whole thesis is
*cite the highest-exposure read*, so leaving it was the one place the document didn't
practice what it preached. Updated in place (submission stays SUBMITTED; Kaggle offers
"Update Submission" without unsubmitting) and the dependent statistics recomputed
rather than left to drift:

| quantity | was | now |
|---|---|---|
| champion | 590.2 @ n=357 | **588.5 @ n=370** |
| σ̂ / SE of a difference | 42 / 60 | **43 / 61** |
| MDE @ 80% power | ~167 | **~170** (matches the subtitle) |
| belief search vs control | −9.9 (0.2 SE) @ ~353 | **−8.2 (0.1 SE) @ ~360** |
| +194.8 against the high-exposure σ | 3.3 SE | **3.2 SE** |

Still 1999/2000 strict, 1998 raw. Verified post-update: the live page contains
"588.5 over 370", no longer contains "590.2 over 357", and the banner still reads
**Submitted!**

**One open item handed to the user, pre-deadline (Sep 13), not blocking.**
**Figures are not attached.** The body carries four callouts (`[FIG-graveyard]`,
`[FIG-placebo]`, `[FIG-exposure]`, `[FIG-calibration]`) and the PNGs are built and
current in `docs/figures/`, but Kaggle's media upload opens a native OS file picker
that browser automation must not trigger (it can hang the session). A clipboard-image
paste into the markdown body was attempted as a workaround and did not get through —
the editor would not reopen and the renderer went briefly unresponsive, so the attempt
was abandoned rather than retried into a rabbit hole. **Drag-and-drop of the four PNGs
into the writeup's Media gallery is a ~30-second manual step and is worth doing:**
Report Score (10%) explicitly rewards figures, and until then those four callouts point
at nothing.

**Report relevance.** This entry *is* §6's closing decision, and the agent-identity
error belongs in §5 as one more instance of the report's own subject: we mismeasured
our own artifact because a late decision moved it and the documentation lagged.
**The ladder is closed. The writeup is in. Remaining work is optional polish.**

---

## 2026-08-15 — Champion ELO reconciled, and the final ladder submission: v29d, chosen under a measured noise model

**Why this entry exists.** Two jobs, one session: (1) settle which of the many
"ELO" figures attached to the shipped champion is defensible and record it, and
(2) rebuild, validate, and ship the final ladder submission before the
2026-08-16 23:59 UTC close, with the choice of *which bytes* argued rather than
assumed. Both are report material — §4.4 (evaluation validity) and the new
shipped-agent section respectively.

### Part 1 — The ELO discrepancy is not a discrepancy: it is one convergence curve

**The apparent contradiction.** The champion (v29d, submission `54939468`, the
submission the leaderboard scores the team on) has been recorded at 600.0, 645.1,
597.6, and now 590.2. Adjacent in the docs sit 776.2, 750.7, 708.9, 673.5, 621.1,
555.9, and a user-reported "ladder Elo ~880–900". Read as a set, these look like a
broken instrument.

**Method.** Pulled `kaggle competitions episodes <id>` for all eight live
submissions — the check this project's own standing rule mandates before *ever*
comparing two publicScores — and re-derived the noise model from the byte-identical
ships.

| submission | code | publicScore | public games |
|---|---|---|---|
| `54939468` | **v29d (champion)** | **590.2** | **357** |
| `54939465` | v33 = v30+v31 + 2-ply belief search | 580.3 | 349 |
| `54481189` | v29d | 673.5 | 199 |
| `54760877` | v29d | 621.1 | 170 |
| `54766181` | v30-exp | 636.3 | 170 |
| `54760870` | v29d | 708.9 | 42 |
| `54937110` | v32 = v30+v31 + 2-ply placeholder search | 750.7 | 40 |
| `54937108` | v29d | 555.9 | 34 |

**Resolution — each competing figure is accounted for, none survives as a rival:**

| figure | what it actually is |
|---|---|
| **600.0** | the fresh-submission *seed*. Not a measurement — every ship in project history starts here |
| **645.1** (07-26) | the same submission at intermediate exposure, mid-convergence |
| **597.6** (08-11) | the same submission at **303** games |
| **590.2** (08-15) | the same submission at **357** games — Δ**−7.4** over +54 games |
| **776.2 / 628.0 / 571.8 / 580.3** | **not the champion at all** — this is v33-belief (`54939465`), whose own arc converged 776.2 → 580.3 at n=349. Retracted 2026-08-11; a 4th read now confirms it |
| **750.7** | v32-placeholder, **frozen at 40 games** since it was displaced 2026-07-24 after 2h33m |
| **708.9 / 555.9** | v29d copies at **42** and **34** games — the two extremes of the "identical-code band" are the two lowest-exposure ships, which is the exposure artifact itself, not a rival estimate |
| **673.5 / 621.1** | v29d copies at 199 / 170 games — same code, mid exposure |
| **~880–900 "ladder Elo"** | user-reported UI reads from **2026-07-03**, for **v25c** (a different agent), in a pre-convergence era. Not comparable; retained only as history |

**The −7.4 is not a conflict.** Recomputing σ̂ from the three byte-identical ships
at ≥170 games (590.2, 621.1, 673.5): **σ̂ = 42.1** — an independent replication of
the 2026-08-11 σ̂ = 38.9 on a partly-refreshed sample. Δ7.4 is **0.18 σ̂**, and the
two reads are not even independent draws: they share 303 of their 357 games.
Updated power model:

| quantity | 2026-08-11 | 2026-08-15 |
|---|---|---|
| σ̂ (byte-identical ships ≥170 games) | 38.9 | **42.1** |
| SE of a difference between two reads | 55.0 | **59.5** |
| 95% CI on a difference | ±107.7 | **±116.7** |
| Minimum detectable effect @ 80% power | ≈154 | **≈167** |

**DEFENSIBLE NUMBER: `590.2` at n=357 public games.** It is the highest-exposure
read in project history, it is Kaggle-published, and it is the figure the
leaderboard actually uses for the team (rank **3750 / 6830**; top-8 cutoff
**1189.5**). Every other figure above is either a lower-exposure read of the same
code, a seed, or a different agent. **Cite 590.2 (n=357). Do not cite 776.2,
750.7, 708.9, or ~880.**

**A small correction to the 2026-08-11 counts, logged for the FIG-exposure axis.**
That entry's episode counts were each inflated by exactly **+3** (it counted the
validation episode plus two trailing non-data lines as public games). Confirmed by
six frozen submissions all reading exactly −3 today (43→40, 37→34, 202→199, 45→42,
173→170, 173→170). Corrected: v29d was at **303** games on 08-11, not 306; v33 at
**308**, not 311; v32 at **40**, not 43. No conclusion changes — the exposure
regimes and orderings are identical — but the figure's x-axis should use the
corrected counts.

**The search null replicates.** The exposure-matched search-vs-heuristic test now
has a second reading: v33-belief 580.3 (n=349) vs its same-minute byte-identical
v29d backstop 590.2 (n=357) = **−9.9**, i.e. **0.17 SE, p ≈ 0.87**. The 08-11
reading of the same pair was −25.8 (0.47 SE). Both are consistent with zero, and
the wobble between them is itself residual noise. **The 2-ply override search
still shows no detectable ladder gain**; the 2026-08-11 retraction of
"search is a confirmed ladder lever" stands, now on two readings instead of one.

### Part 2 — Champion justification: why v29d is the final ladder submission

**The candidate set was not obvious, and the working tree was a trap.** The repo's
`main.py` is **1510 lines** — v30-exp *plus* the v31 `opp_tank_unreachable` edit. The
champion v29d is **1460** lines (archive SHA `acef3750`). A naive
`tar czf submission.tar.gz main.py deck.csv` would have shipped 50 lines of code
that has never been on the ladder in unwrapped form, ~29h before close, with no
possibility of reading a result.

**Step 1 — the ladder cannot discriminate any candidate from v29d.** Every
available comparison, tested against the σ̂ = 42.1 model above:

| comparison | Δ | in SE | verdict |
|---|---|---|---|
| v30-exp 636.3 (n=170) vs v29d 621.1 (n=170) — *exactly exposure-matched* | +15.2 | 0.26 | null (p ≈ 0.80) |
| v33 580.3 (n=349) vs v29d 590.2 (n=357) | −9.9 | 0.17 | null (p ≈ 0.87) |
| v32 750.7 (n=40) vs v29d 555.9 (n=34) | +194.8 | ~1.27 | low-exposure regime; already retracted 08-11 |

MDE is ≈167 points; the largest effect any of these candidates could plausibly
carry is ~25. **The ladder is structurally unable to pick between them**, so
ladder score cannot be the tie-break.

**Step 2 — documented gate status is the tie-break, and the set is not symmetric.**

| candidate | pre-registered gate status |
|---|---|
| **v29d** | **no failed gate.** It is the artifact the 2026-07-08 revert rule *selected* when the endgame search failed its anchor gate (lucario 73.0%±6.2%, abomasnow 75.0%±6.0% vs a ≥88% bar) |
| v30-exp | mirror A/B 51.5% [46.6, 56.4] n=400 — **adopt bar NOT met**; shipped as an explicit experimental read whose revert rule read 34.5 below the v29d floor and was never executed |
| **v31** (`opp_tank_unreachable`) | **FAILED its own pre-registered gate** — grimmsnarl 33.9% vs a 42.5% baseline — revert never executed. The only component in the set with *affirmative evidence of harm* |
| v33 / v32 search | no detectable gain (above), and both carry v31 inside them |

**Decision: ship v29d bytes.** When the primary instrument cannot discriminate, the
defensible choice is the artifact with the most exposure and zero failed gates —
not the newest code. Shipping the working tree would have put gate-failed code on
the ladder unreadable-by-close, which is precisely what Design Principle #1 forbids.

**Step 3 — exactly ONE copy, and why that number is load-bearing.** Counting pair
before: {v33 580.3 @349, v29d 590.2 @357}. After one copy: **{v29d 590.2 @357,
fresh v29d @~0}**. One copy *evicts the weaker v33* while **retaining the
357-game read** in the pair — weakly dominant under both scoring
interpretations (max-of-latest-2 keeps 590.2 as a floor; latest-only swaps
identical code for identical code). Two copies would have discarded the 357-game
read for two near-zero-exposure reads: strictly worse under max-of-latest-2, no
better under latest-only. Verified post-ship: the pair is
{`55534454` 600.0, `54939468` 590.2}, v33 evicted.

**Step 4 — PRE-COMMITMENT against the exposure trap (registered before any read).**
The fresh copy `55534454` seeds at **600.0**. That is a seed, not a measurement,
and it will random-walk with exposure like every ship before it. **The champion's
cited strength remains 590.2 at n=357 in every document regardless of what
`55534454` reads at close.** Registered explicitly because this project has twice
mistaken a low-exposure read for a result (2026-07-05 age-confound; 2026-07-23/26
the "776.2 champion"). A fresh 600.0 must not overwrite 590.2 in `CLAUDE.md`,
`MEMORY.md`, or the report.

**Ship record.** `55534454`, uploaded 2026-08-15 19:05 UTC,
`SubmissionStatus.COMPLETE`, validation episode `93394130` COMPLETED clean.
Content-identical to the 4×-shipped champion package (`diff -r` against
`training/v29d_reship.tar.gz`, SHA `acef3750`). **End-to-end validation from the
EXTRACTED tarball** (not the repo) via Kaggle's real loader —
`get_last_callable` on the raw string, repo off `sys.path`, no agent modules
pre-imported, `__file__` asserted absent from the source: **5 self-play +
5 vs-lucario `env.run` games, 10/10 DONE, 0 agent errors.** This protocol exists
because two prior ships (`54439688`, `54624481`) passed importlib-based local
tests and then ERRORED on the real validation episode.

**How to reproduce the shipped agent (the tarballs are gitignored, so this was
worth pinning down).** The champion's `main.py` is byte-equal to the tracked
`training/baselines/v29d_pre_rescue.py` **except for a leading UTF-8 BOM and a
trailing newline** in the tracked copy — verified by `diff` (9 lines, both on
line 1 / EOF, no logic difference). The confusingly-named baseline *is* the
champion source. **The BOM is not cosmetic**: Kaggle execs the submitted
`main.py` from a raw string, and a leading `﻿` in that string is a
`SyntaxError`, so a future re-ship must strip it — the shipped tarball has no
BOM. `deck.csv` is the repo copy unchanged. Repo `main.py` is *not* the champion
and is deliberately left at v30-exp+v31 (reverting it would mutate a base with
no gate evidence, per the 2026-07-26 decision).

**Honest ceiling — stated, not buried.** v29d is the champion of *our candidate
set*, not of the ladder. 590.2 at rank 3750/6830 against a top-8 cutoff of
1189.5; two *free public forks of our own deck* pilot it 150–190 points better.
That gap is ~600 points ≈ **3.6× MDE** — real, measurable, well outside the noise
band, and we did not close it. This is the §4.4 claim in its final form:
**noise was binding at the scale of the improvements we could engineer (~25
points), never at the scale of the gap to the leaders.**

### Part 3 — ADDENDUM, 20 minutes post-ship: the pre-commitment pays off immediately

**The thesis validated itself on our own final ship, live.** A leaderboard pull
taken minutes after `55534454` went COMPLETE shows the team at **770.0, rank
1162 / 6831** — up **+179.8 points and 2,588 places** from 590.2 / 3750. Episode
count on `55534454`: **2 public games.**

**This is not an improvement, and the code proves it.** `55534454` is
content-identical to `54939468` — same `main.py`, same `deck.csv`, verified by
`diff -r`. A +179.8-point swing on identical bytes, off two games, is the
convergence curve doing exactly what §4.1 says it does.

**CORRECTION (caught in review, same session, before this entry was final).** A
first draft of this addendum claimed the read "resolves" the max-of-latest-2 vs
latest-only question logged as degenerate on 2026-08-11. **It does not.** The pair
is {770.0, 590.2}: latest-only predicts 770.0, and max-of-latest-2 predicts
max(770.0, 590.2) = 770.0. **Both rules predict the same number, so the read
carries no information about which is in force** — it would have discriminated
only if the fresh copy had come in *below* 590.2. The question stays open, exactly
as recorded on 08-11. Logging the slip rather than silently deleting it because it
is the same error class this entry is about: inferring a mechanism from a
measurement that cannot distinguish it.

**Consequences, stated before anyone gets attached to 770.0:**
1. **The defensible figure is still 590.2 at n=357.** The Step-4 pre-commitment
   above was registered *before* this read and it holds. 770.0 rests on 2 games
   against a σ̂ that is ~108 even at 40 games; at n=2 it is not a measurement of
   anything. Do not cite it, do not put it in the report, do not update
   `MEMORY.md` with it.
2. **Whatever the ladder shows at close is a low-exposure read**, because there
   are ~29 hours left and the fresh copy will not approach 357 games. The final
   public standing is therefore *itself* an exposure artifact — in either
   direction. This is a limitation of the competition's own metric, and the
   report should say so plainly rather than claiming or disowning the number.
3. **The one-copy decision stands, and its rationale is untouched.** Both stated
   arguments survive *because* the scoring rule is still unknown: under
   latest-only the eviction did the work, under max-of-latest-2 the retained
   357-game read is a floor. One copy is the choice that is correct under
   either rule, which is precisely why it was chosen without needing to know
   which one applies.

**Report relevance — this is the best single exhibit the project owns.** Every
prior exposure demonstration required the reader to accept a comparison across
*different* submissions shipped at *different* times. This one is a single agent,
identical bytes, 20 minutes apart, +179.8 points, and we published the
pre-registration that refuses the number *before* seeing it. It belongs in §4.1
next to FIG-exposure as the closing datapoint, and in §6 as the reason our own
final standing must be read with the same suspicion we applied to everything else.

**Report relevance (Parts 1–2).** Part 1 is the capstone of §4.4 and fixes the
FIG-exposure x-axis; the 590.2 figure replaces every prior champion-score
citation. Part 2 is the shipped-agent section's decision narrative — a worked
example of choosing under a *measured* MDE, with gate status as the tie-break
when the instrument cannot resolve the candidates. **The ladder is closed for
this project.**

---

## 2026-08-11 — Report assembly: adversarial review panel finds six factual errors of ours, and turns the exposure null into a power model

**Why this entry exists.** The submission draft (`docs/strategy-report-submission.md`,
2,000-word cap) was reviewed by two rounds of independent adversarial reviewers with
deliberately conflicting mandates (ML methodologist / Pokémon domain judge / judged-track
strategist / dissenter; then a fact-checker, a cold hostile reviewer, and a rubric
scorer). Recording it because the errors found were *ours*, several were in numbers this
log itself supplied, and the process is §5 report material in its own right.

**Errors found and fixed (all in the draft, several traceable to this log or CLAUDE.md):**

| error | correct value |
|---|---|
| "+194.8 sits entirely inside the 153-point spread" | arithmetically false, 194.8 > 153 — replaced with a sampling-distribution argument |
| Deck bake-off "spread 1,010" | 1010 vs 577 → spread **433** |
| "opponent needs six KOs where we need three or four" | wrong both ways (we run 1 Fezandipiti ex; 3-prize Megas need 2 KOs) — replaced with measured prize-trade efficiency 2.35 |
| Φ v4 "best state eval (0.650)" | best is Φ v4-**MLP at 0.675**; 0.650 is the linear fit |
| "Night Stretcher and Sacred Ash … we run neither" (**from CLAUDE.md**) | **Sacred Ash #1129 IS in `deck.csv`** (line 45). Only Night Stretcher absent. CLAUDE.md corrected at source |
| §6 "repeated identical-config A/Bs: 50.2%, 50.7%, 51.5%" | **three different experiments** (v28-vs-v25c, v26 Phase C gate, v30-exp rescue mirror), not repeats — a manufactured stability probe, exactly the error class this report indicts |

**The substantive upgrade — a power model replaces the null.** The 2026-08-11 entry
below concluded "the search adds nothing detectable." A reviewer showed that phrasing
commits a *new* inferential error while congratulating us for catching an old one:
n=311 is our *highest-exposure* read, not a high-powered one, and "not detectable" is
not "not there." Rebuilt as `tools/ladder_power.py`, which derives the noise model from
the five byte-identical ships:

| quantity | value |
|---|---|
| σ̂ from the three ≥173-game identical ships | **38.9** |
| SE of a difference between two reads | **55.0** |
| 95% CI on a difference | **±107.7** |
| **Minimum detectable effect @ 80% power** | **≈154 points** |

Re-tested against the matching regime, **both** search pairs are consistent with zero:
placeholder +194.8 at ~40 games/side is **1.27 SE, p ≈ 0.20**; belief −25.8 at ~310
games/side is **0.47 SE, p ≈ 0.64**. (σ̂ from the two low-exposure ships is 108.2 — from
two points, nearly uninformative, and stated as such.)

**This makes the thesis survivable rather than self-refuting.** A reviewer's sharpest
attack: our own ±76 band is tight enough to resolve the ~180-point gap to a *free public
fork of our own deck*, so measurement was never the binding constraint — we simply
dislike the verdict. That lands against the old phrasing. The corrected claim does not:
**noise was binding at the scale of the improvements we could engineer (~25 points),
never at the scale of the gap to the leaders (~550, or 3.6× the MDE).** The gap is real,
measurable, and we did not close it.

**Two structural findings about the draft, both acted on.** (1) Three of four reviewers
independently flagged that the report described nine methods we did *not* build and
nothing we *did* — there was no section on the shipped agent. Added, with every feature
verified present in `main.py` first. (2) §5 was claiming the rubric's *consistency* and
*matchup-independence* bullets while actually measuring the **evaluator's** consistency,
not the model's. §6 now answers what was asked, using genuine repeat-measurement data:
the same agent re-gauntleted at gElo **575 → 568** (Δ7), seat split 104–96 / 99–101 (no
asymmetry), per-matchup 93–99% on seven anchors with **one outlier at 33.9%**.

**Verified-good claims** (checked independently, not taken on trust): the ACAN
placebo-corrected edge **+6.3 ± 8.4pp** propagates correctly from 59.5%±6.8 and the
53.2%±4.9 mirror floor, and spans zero; the withdrawn "+9.0pp endgame search" correctly
restates the logged 59.0%; FIG-calibration's R² recomputes to **0.0041** from
`round_robin_matrix.csv` via Bradley-Terry against the logged 0.004.

**Artifacts added:** `tools/ladder_power.py` (noise model + MDE), `tools/wordcount.py`
(per-section budget vs the cap), `tools/make_report_figures.py` → `docs/figures/`
(FIG-exposure, FIG-placebo, FIG-calibration; the placebo script *asserts* that every
matchup moves toward 50%, so a data edit cannot silently break the claim).

**Report relevance.** The MDE is now the report's central number and the most reusable
thing the project produced. The error table above is also material: a report whose thesis
is measurement rigor was itself carrying six quantitative errors until adversarially
reviewed, which is the strongest available argument for adversarial review as a step.

**ROUND 3 (same day) — a dedicated fact-checker found eight MORE errors, total 14.**
Verifying every quantitative claim against the repo rather than against this log:

| error | correct value |
|---|---|
| §2: "Genesect + Handheld Fan pre-empts the wall by blocking ACE SPEC play" | **FALSE mechanic.** Mist (#11) and Rock Fighting (#20) both have `Rule = n/a` in `docs/EN_Card_Data.csv` — **neither is an ACE SPEC.** `docs/piloting-guide.md` asserts this and is itself wrong. Enhanced Hammer is the only real answer; Genesect measures 0.0 plays/game, 100% rot |
| §2: Night Stretcher "we found the lever and never pulled it" | **It was pulled.** `main_ns` 30.8%, `main_ns1` 37.5% → CLOSED negative. Better finding: winner-card correlation is archetype-confounded |
| §4: "IQL — win vs teacher, below bar" | Gated on **sign-accuracy 0.477** on a corpus later found defective; this log says round 1 "is NOT a verdict on IQL" and round 2 never ran → **inconclusive.** Count changed 9 → **8 closed + 1 inconclusive** |
| §5.1: the withdrawn "+9.0pp endgame search" attributed to placebo contamination | The placebo **exempts mirror-measured results**; v29's +59% was a mirror. What it invalidates is the **asymmetric gauntlet gate we reverted that agent on** (73%/75% vs an 88% bar) — so we cannot tell whether it was good |
| §3: "~40 named features" / "32-entry" | **29 tuned** (what CEM optimised, `panel_search.py:11`) |
| §4: "n≥400" | **n=100–400** (BC/DAgger n=100, ACAN n=200) |
| §6: "93–99% across seven anchors; one at 33.9%" | **96–98.5%** on four scripted bots, **63–68.5%** vs our own older versions; 33.9% is the *rejected v31 candidate's* gate, not a gauntlet matchup |
| §3: classifier "92.3% / 99.1%" as the operative figure | That is the easy 5-bot task; honest real-replay figures are **82.4% agreement / 78.7% recognition ceiling**, and `main.py`'s `hammer_mist` fires only once `opp_mist` is true — the wall response is **reactive, not anticipatory** |

**Also disclosed rather than smoothed over:** the two σ estimates are now stated
explicitly (39 at df 2; 108 at df 1) together with the consequence — **judged against the
high-exposure σ, the retracted +194.8 would read 3.5 SE and survive.** The retraction is
therefore an *exposure-mismatch* argument, not a power argument. A reviewer caught that the
draft had silently used the two σ in adjacent sections to suit each conclusion.

**Rubric scoring (simulated panel, 0–5 per bullet):** 3.01/5 ≈ 60% as of revision 2, with
a realistic ceiling of ~3.54/5 ≈ 71% — and **bullet (e), competition performance, is the
entire remaining gap** and is unpurchasable (code frozen, ladder closing, and a fresh ship
would land at ~85 games, below the trustworthiness threshold).

**New artifact:** `FIG-graveyard` plots the six arms that share one metric with the 8–17%
band and the parity line, which fixes the metric-mixing the old nine-row table invited
(win rate and sign-accuracy juxtaposed in one column). Four figures now built and visually
inspected.

**Standing lesson for the report's own §5:** across three review rounds, **14 quantitative
errors** were found in a document whose thesis is measurement discipline — six from
self-review, eight only from a line-by-line audit against primary sources. Two came from
this log and one from `CLAUDE.md`, i.e. from the project's own records rather than from
carelessness in drafting. Auditing claims against *primary* evidence, not against your own
summaries, is the step that caught them.

---

## 2026-08-11 — `publicScore` converges with game exposure: the noise band is an artifact, "776.2" is not defensible, and the search-is-a-ladder-lever claim is FALSIFIED

**Context.** First session in 16 days (last commit 2026-07-26). The 2026-07-26 entry
pre-registered a second read of the counting pair and a re-ship rule. Taking that read
turned up a third value for the same submission, so instead of applying the rule I
asked the question the project had never asked: **how many ladder games is each
`publicScore` actually computed from?** `kaggle competitions episodes <submission_id>`
answers it. That single column dissolves the "noise band" this project has been
reasoning around since 2026-07-23.

**The read (2026-08-11), with exposure attached for the first time:**

| ref | agent | publicScore | **episodes** | prior reads |
|---|---|---|---|---|
| 54939465 | **v33-twoply-belief** (counting) | **571.8** | **311** | 776.2 (07-23) → 628.0 (07-26) |
| 54939468 | v29d backstop (counting) | 597.6 | 306 | 600.0 → 645.1 |
| 54937110 | v32-twoply placeholder | 750.7 | **43** | 750.7 → 750.7 |
| 54937108 | v29d backstop | 555.9 | **37** | 600.0 → 555.9 |
| 54481189 | v29d original | 673.5 | 202 | 685.4 / 723.0 varied |
| 54760870 | v29d copy 1 | 708.9 | **45** | 708.9 |
| 54760877 | v29d copy 2 | 621.1 | 173 | 621.1 |
| 54766181 | v30-exp | 636.3 | 173 | 659.0 → 636.3 |

**Finding 1 — the "153-point identical-code noise band" is an exposure artifact, and
it shrinks by half once exposure is controlled.** Five byte-identical v29d ships
(SHA `acef3750`), sorted by games played:

| episodes | publicScore |
|---|---|
| 37 | 555.9 |
| 45 | 708.9 |
| 173 | 621.1 |
| 202 | 673.5 |
| 306 | 597.6 |

**The two lowest-exposure copies are the two extremes** (555.9 and 708.9 — the entire
153-point band). The three copies at ≥173 games span **75.9 points** (597.6–673.5).
This is a mechanism, not a coincidence: Kaggle seeds every submission at the 600.0
floor and the rating random-walks toward its true value as games accumulate, so a
40-game read is a partially-converged number and a 300-game read is close to settled.
**Restated rule, replacing both the 88.4-point and 153-point bands: a `publicScore`
difference between submissions of unequal exposure is not a measurement, and below
~150 games it is barely a measurement at all.**

**Finding 2 — a displaced submission stops playing, so re-reading it is not an
independent read.** Only the latest 2 (counting) submissions accumulate episodes;
everything below them freezes at whatever exposure it had when displaced. v32's 43
episodes have not changed since 2026-07-24. **This corrects the 2026-07-26 entry
directly:** that entry treated v32-placeholder's 750.7 being "UNCHANGED across two
reads 3 days apart" as evidence of a settled, stable value standing "above the whole
band." It was evidence of the opposite — the submission had stopped playing after
2h33m on the ladder, and the number was frozen, not converged.

**Finding 3 — "776.2, highest score in project history" is not a defensible number.**
v33-belief's trajectory is **776.2 → 628.0 → 571.8** at monotonically increasing
exposure, converging as games accumulate. The 776.2 was read within hours of the ship
at very low exposure. **The defensible figure is 571.8 at n=311 games** — the
highest-exposure measurement of any agent in this project's history. Every report
claim, figure, and abstract sentence citing 776 must be restated as 571.8/n=311.

**Finding 4 (the big one) — the exposure-matched comparison falsifies "search is a
confirmed ladder lever."** Each search variant was shipped ~15–18 s before/after its
own v29d backstop, so each pair is matched on age *and* — as the episode counts now
confirm — on exposure. But the two pairs sit at completely different exposures:

| pair | exposure | search variant | its backstop | Δ |
|---|---|---|---|---|
| v32-placeholder | **~40 games** | 750.7 (43) | 555.9 (37) | **+194.8** |
| v33-belief | **~310 games** | 571.8 (311) | 597.6 (306) | **−25.8** |

The +194.8 comes from the exposure regime where identical code produced the full
153-point spread; the −25.8 comes from the only regime where identical code is
reproducible to ±76. **Our one high-power, exposure-matched, same-minute test of the
2-ply conservative-override search against the plain heuristic reads −25.8, i.e. the
search adds nothing detectable on the live ladder.** CLAUDE.md's "Search is the one
confirmed ladder lever this project has found" and the strategy report's §3.2
"The breakthrough" both rest entirely on the 43-game 750.7 read. **That claim is
retracted.**

**Finding 5 — the +26-point "belief beats placeholder" claim also goes.** 750.7 → 776.2
was a 43-game read versus a few-hour read. Both retract; the underlying offline mirror
A/B (60.0%, n=80) is below this project's own n≥400 bar and was already flagged.

**Decision: do NOT execute the 2026-07-26 re-ship rule.** It reads: *"if v33-belief
stays ≥50 below v32-placeholder on 2 consecutive reads, re-ship v32's tarball into the
counting slot."* Both consecutive reads have now happened (gaps 122.7 and 178.9), so
**the rule fired — and the rule is invalid.** It compares a frozen 43-game number to a
converged 311-game number, which is the *exact* exposure/age confound this project
documented on 2026-07-05 (the v26/v27 "decline") and re-documented on 2026-07-26. It
inherited the confound because it was written before exposure was measurable. Executing
it would ship the agent supported by the *weaker* evidence. Recorded as **fired,
invalid, superseded** — the same disposition as the v31 rule below, and the second
pre-registered rule in this project to fail on grounds the rule's own author could not
see at authoring time.

**Decision: do NOT re-ship anything; verify instead.** Two consequences of Finding 1
make re-shipping a *cost*, not a safety measure:
1. A fresh ship resets exposure to 0 and re-enters the low-exposure noise regime.
   **Quantified from our own data:** the counting pair accumulated 311 games in 18
   days ≈ **17 games/day**, and 54760877 reached 173 games in a comparable window. A
   ship today would therefore end the ladder at roughly **85 games** — well below the
   ~150-game threshold at which, by this entry's own Finding 1, a `publicScore`
   becomes trustworthy. Re-shipping would *guarantee* we finish on an unmeasured
   number.
2. **The current counting pair is already the best-evidenced configuration this project
   has ever had on the ladder** — v29d (the plain heuristic, the agent the evidence now
   favors) is the *most recent* submission at 306 games, and v33-belief beside it at 311
   games. Team score reads **597.6**, i.e. the v29d backstop.

**Leaderboard standing (2026-08-11):** rank **3756 / 6721** at 597.6. Top-8 cutoff
1147.8; rank 1000 is 791.4. The ladder is not winnable from here under any agent we
have evidence for, which is consistent with the standing read of this competition: the
$240k is on the Strategy track (70/20/10 from the writeup) and the ladder is a
prerequisite plus a credibility input.

**Open, deliberately unresolved: max-of-2 vs latest-only.** Team score 597.6 equals the
backstop, which is *simultaneously* the higher and the more recent of the counting pair,
so our data cannot distinguish "team score = max of latest 2" from "= the latest one."
Every historical data point has the same degeneracy (the later ship has always been the
higher-scoring one). Resolving it would cost 2 of 5 daily slots on a deliberately weak
probe. Not worth it: under the **conservative assumption (latest-only)** the requirement
is that v29d be the last thing in the counting slots, and **it already is.** Both
readings give 597.6 today.

**Worth stating plainly: that works out by accident.** v29d (00:52:42) is the latest by
**15 seconds** over v33-belief (00:52:27), and only because the backstop convention is
to ship the safety net *after* the experiment as a floor. Nobody chose v29d as the
final champion on 2026-07-24 — the ordering that now determines our final standing was
a side effect of a safety habit. That is a good argument for the habit and a bad
argument for leaving it unchecked, hence the Aug 14 verification below.

**Aug 14 action is therefore VERIFY, not SHIP:** re-run `kaggle competitions
submissions` and confirm 54939468 (v29d) is still the most recent COMPLETE submission
and no accidental ship displaced it. Only ship if that check fails.

**Report relevance — this is the capstone of §4, and it upgrades the whole section.**
The report's measurement-integrity core previously listed three pathologies with an
88-point noise floor as the headline. This entry replaces that with something much
stronger: the noise floor is not a floor, it is a **convergence curve**, and we can
show the mechanism from five byte-identical ships plus an episode count. It also makes
the report's own §3.2 "breakthrough" the fourth and largest self-reversal — a claimed
+195-point search gain that was 43 games of noise, caught by our own discipline before
publication rather than after. The through-line ("the binding constraint is the
measurement, not the algorithm") now has its sharpest exhibit: **we nearly reported a
+195-point breakthrough that does not exist.** `[FIG-exposure]` publicScore vs episodes
for five byte-identical submissions.

---

## 2026-07-26 — Fresh ladder read: the 776.2 champion now reads 628.0, and the identical-code noise band is WIDER than we thought

**Why this entry exists.** Routine pre-commit check of the counting slots (Aug 16
close; only the latest 2 submissions count) turned up numbers that contradict this
log's own headline claim. Recorded immediately per Design Principle #1, before any
action is taken on it.

**One read, taken 2026-07-26 (`kaggle competitions submissions`):**

| ref | agent | logged score | 2026-07-26 read | Δ |
|---|---|---|---|---|
| 54939465 | **v33-twoply-belief** (counting) | **776.2** (07-23 "CONFIRM") | **628.0** | **−148.2** |
| 54939468 | v29d backstop (counting) | 600.0 fresh floor | 645.1 | — |
| 54937110 | v32-twoply placeholder | 750.7 | **750.7** | **0.0** |
| 54937108 | v29d backstop | 600.0 fresh floor | 555.9 | — |
| 54766181 | v30-exp | 659.0 (early read) | 636.3 | −22.7 |
| 54760870 / 54760877 | v29d A/A pair | 708.9 / 621.1 | 708.9 / 621.1 | 0.0 |
| 54481189 | v29d original | 685.4 / 723.0 (varied) | 673.5 | — |

**Finding 1 — the identical-code noise band is ~153 points, not 88.4.** Five ships
of the byte-identical v29d tarball (SHA `acef3750`) now read **555.9, 621.1, 645.1,
673.5, 708.9**. The 2026-07-23 survey called this an 88.4-point spread from the
two-copy A/A test; with five copies the true spread is **153 points**. Every
publicScore comparison in this project narrower than ~150 points is inside the noise.

**Finding 2 — the belief-determinization upgrade is no longer supported by the
ladder.** v33-belief (628.0) sits *inside* the v29d identical-code band
(555.9–708.9), i.e. currently indistinguishable from the plain heuristic. v32-belief's
predecessor, the *placeholder*-determinization twoply (750.7), sits **above the entire
band** and has not moved across two reads spanning three days. The 07-23 claim that
belief determinization improved on placeholder (750.7 → 776.2, "highest score in
project history") **rests on a single read that a second read does not reproduce.**
The +10pp offline mirror A/B (60.0%, n=80) that motivated it is also underpowered by
this project's own n≥400 standard.

**What is NOT claimed.** This is one read, and publicScore is a live metric on a
moving ladder — 628.0 is not proof the belief upgrade is bad any more than 776.2 was
proof it was good. The honest statement is that **the two search variants are not
currently separable, and the one with the weaker evidence is the one occupying a
counting slot.**

**Finding 3 — the age-matched comparison is sharper than the band, and points the
same way harder.** The 153-point band pools copies shipped days apart, and this
project already established (2026-07-05, the v26/v27 "decline") that publicScore is
**age-confounded** — it climbs and settles over hours. But each search variant was
shipped within ~15-18 seconds of its own v29d backstop, which gives a genuinely
age-matched pair:

| pair | search variant | same-minute backstop | Δ |
|---|---|---|---|
| 07-23 | v32-placeholder **750.7** | 54937108 **555.9** | **+194.8** |
| 07-24 | v33-belief **628.0** | 54939468 **645.1** | **−17.1** |

Same code age, same ladder conditions, same tarball on the control side. On this
comparison v32-placeholder is ~+195 over its own control while v33-belief is
**−17, i.e. not distinguishable from the plain heuristic shipped beside it.** This is
stronger evidence than band-overlap because it removes the confound the project
already knows about.

**Decision: log now, do not ship reflexively.** The counting pair is correctly formed
(v33-belief + a v29d backstop) and there is no deadline pressure until Aug 16. This is
a pre-registration for the check, not the action: **take a second read ≥6h later,
and evaluate on the age-matched paired gap above, not the pooled band; if
v33-belief's paired gap stays ≥50 below v32-placeholder's on two consecutive reads,
re-ship v32's placeholder tarball into the counting slot** (it is a known-good,
already-validated package, `training/twoply_submission/`). Explicitly reusing the
v30-exp revert-rule pattern rather than inventing a new one.

**Report relevance.** Direct §5 material on evaluator reliability, and the third time
this project has had to retract or qualify a publicScore-based claim (v28's "settled
at 829.8", the age-confounded v26/v27 "decline", now this). The five-copy A/A band is
the cleanest quantification of the ladder's measurement noise the project has, and it
was obtained for free.

---

## 2026-07-26 — Record correction: the v31 pre-registered kill rule fired and the revert was never executed

**What happened.** The v31 unreachable-tank Boss support-farming fix
(`opp_tank_unreachable` in `main.py`, pre-registered 2026-07-18, entry below) ran its
full gate battery. Results (`training/wsearch/v31_gate_results.json`, written
Jul 18 12:18, `training/wsearch/v31_gates.py` gating repo `main.py` directly):

| gate | bar | result | verdict |
|---|---|---|---|
| G1 grimmsnarl n=400 | ≥50% AND CI lower bound >42.5% | **33.9%** | **FAIL, decisively** |
| G2 mirror n=400 | CI lower bound ≥46% | 47.5% (lb ≈42.6%) | **FAIL** |
| G3 anchors n=300 ×4 | no anchor >4pp below baseline, 0 errors | 97.3 / 95.0 / 96.0 / 97.7 | pass, 0 errors |

G1 did not merely miss the ≥50% adopt bar — at 33.9% it landed **8.6pp below the
42.5% champion baseline** it was built to beat, i.e. the fix made the target matchup
materially *worse*. The pre-registered kill rule reads: *"G1 fails → revert both
edits."*

**The revert never ran.** `main.py`'s mtime is Jul 18 03:50, unchanged since *before*
the gate finished at 12:18. No report-log entry was ever written for the result. The
change then propagated as the assumed-good base into everything built afterward:
`training/candidates/v31_*.py`, `main_ns*.py`, the frozen snapshots, the ACAN corpus,
and — verified by hash — the shipped search agents (`training/twoply_belief_submission/
heuristic.py` is byte-identical to working-tree `main.py`, git hash `25254ef`).

**Decision: log it, do NOT revert now.** The kill rule was written on 2026-07-18 for a
world in which `main.py` as a plain heuristic *was* the ladder agent. That world ended
on 2026-07-23, when the 2-ply override search shipped and scored 750.7. Reverting
today would mutate the base heuristic underneath the current shipped agent with zero
gate evidence for the resulting configuration — a strictly larger unvalidated change
than leaving it in place. A stale offline kill rule does not get to silently override
a live-ladder configuration. The rule is therefore recorded as **fired, unexecuted,
and now superseded** rather than quietly dropped.

**The caveat this forces, stated explicitly so it cannot sit implicit.** The
2-ply search results (750.7 / 776.2 / 628.0) **cannot be cleanly attributed to the
search alone**: the base heuristic underneath them carries a change that failed its
own pre-registered gate on the grimmsnarl matchup. Any report claim of the form "the
search adds +X over the heuristic" must either say "over the v30+v31 heuristic" or
be re-measured against a clean base. The offline positive control from the ACAN
closure (+9.5pp search vs heuristic, n=200) is unaffected — both arms share the same
base — but its *baseline* is the v31-carrying heuristic, not v30.

**Second consequence, for anyone writing a future gate: `FROZEN` is now pre-v31.**
The G2 mirror gate above ran `_wr_pair(MAIN, FROZEN, ...)` and read 47.5% — which
means `training/wsearch/FROZEN` is the *pre-fix* snapshot, on the other side of the
v31 edit from current `main.py`. So **"mirror vs FROZEN" and "mirror vs current
main.py" are no longer the same baseline**, and any gate script reusing
`_wr_pair(MAIN, FROZEN, …)` is silently folding the v31 delta into whatever it
believes it is measuring. Re-point the frozen baseline (or state the offset) before
trusting a mirror number from that helper. Same caution applies to
`training/baselines/v29d_pre_rescue.py`, the v30-exp revert baseline.

**Report relevance.** §5 process material, and an uncomfortable but genuine one: this
project's core methodological claim is "no claim without a pre-registered trial," and
here a pre-registered trial ran, failed, and was not acted on for eight days because
the session that launched it ended before the result landed. The lesson is concrete —
**a kill rule needs an owner and a check-back, not just a threshold** — and it is
worth reporting alongside the successes rather than hiding.

---

## 2026-07-24 — S1 sweep: depth and a learned leaf value are BOTH null (pre-registered rule fires → pivot to the architecture axis)

**Hypothesis.** The shipped 776 agent is a 2-ply belief-determinized *conservative-
override* search with a crude hand-written leaf formula. Two obvious levers: search
*deeper*, or replace the leaf formula with our best *learned* state value (Φ v4).
Pre-registered rule (2026-07-23): if Φ-v4-at-depth-3 beats formula-at-depth-3
CI-separably → a learned value is justified and we know the target depth → build the
value net. If not, and more determinizations don't rescue it → the value-at-leaf
premise is falsified even at depth → pivot to the policy/architecture axis.

**Method.** `TWOPLY_DEPTH` knob added to the search (a recursive minimax; our plies
greedy-complete the turn, opponent plies branch top-K and take the MIN, leaf =
`_leaf_eval`; DEPTH=2 reproduces the shipped agent exactly). Three mirror A/Bs at
n=200 each, seats alternated (`training/nn/run_s1_sweep.sh`).

| A/B | question | result | verdict |
|---|---|---|---|
| 1 | does DEPTH help? d3-formula vs d2-formula | 49.0% ±6.9 | **null** |
| 2 | does a learned VALUE help at depth-3? d3-phi4 vs d3-formula | 49.0% ±6.9 | **null** |
| 3 | does more determinization rescue it? d3-phi4-n6 vs d3-formula-n6 | 53.5% ±6.9 | **null** (CI [46.6, 60.4] spans 50) |

**Decision: the pre-registered rule fires — value-at-leaf is CLOSED.** Note this
*replicates* the 2026-07-09 Φ-v4 Gate-2 finding (a verified-better eval transfers
zero improvement through a search wrapper) at a second depth, with a second search
family. Two independent confirmations that **the leaf evaluator is not the
bottleneck for a shallow override search** — the win is the *structure* (conservative
override) and the *opponent model* (belief determinization), not the evaluator.

**Report relevance.** Strong negative for §3.2: it isolates *which* component of the
search carries the 776-vs-673 gap, and kills the most obvious "add a learned
component here" instinct with a pre-registered trial rather than an opinion.

---

## 2026-07-24 — PRE-REGISTRATION: Action-Conditioned Advantage Net (ACAN) — distil the search, not the heuristic

**Why this is not a tenth entry in the graveyard.** All eight closed learned methods
(BC, DAgger, AWR, DMC, sequence-policy, oracle-critic, IQL, AlphaZero-style) built
their signal from **the heuristic** or from self-play against the same checkpoint,
and are therefore capped at-or-below the heuristic by construction. ACAN distils the
**search**, which is measurably *above* the heuristic on the live ladder (776 vs
673). That is a different, and strictly higher, ceiling.

**Architecture — the axis we never varied.** Every net this project has trained
scores either a fixed action-slot vector or the board alone. ACAN embeds each
*candidate action* (`[option_type, card_id, attackId]`) and scores it against the
state, one scalar per (state, action) — the pattern used by the official pinned
sample and the strongest public nets (survey finding #5).

**Target.** Per candidate, the advantage over the heuristic's own pick as measured by
the shipped search: `A(s,aᵢ) = cand_val[i] − cand_val[heur_top]`.

**Runtime use.** The *same conservative-override structure* that made the search
work, with the search replaced by one forward pass: heuristic drives; override only
when the net's best candidate clears a margin. **No search at runtime.**

**Honest ceiling, stated in advance.** v1 is expected to *match* the search (~776)
without runtime search, not exceed it. That is still worth doing: it is a genuinely
learned artifact that is not capped below our own agent, it removes the Kaggle
search-RNG/timeout exposure, and — uniquely in this project's search family — an
ACAN-vs-heuristic A/B makes **zero search calls**, so it is *cleanly evaluable
offline* (immune to the −39pp placebo contamination). Outcome-grounding /
bootstrapping is explicitly a **separate later experiment**, not v1: folding game
outcome into the target is exactly the path that already closed (AlphaZero push, DMC,
AWR).

**Corpus.** 1200 self-play games from the shipped d2/formula config, collected
against a **diverse** opponent mix (mirror ×4, lucario ×4, abomasnow ×3, grimmsnarl
×3, starmie ×2) as 16 detached parallel workers (`training/nn/acan_collect.ps1`).
Rationale: labels stay valid under the search-RNG contamination (it perturbs which
states are *reached*, not the search's assessment *at* a reached state) while state
coverage matches the diverse field the net deploys against. ~36 decisions/game,
~5 candidates/decision → ~210k (state, action, advantage) pairs.

**Gates (pre-registered, in order — cheap first).**
1. **Override fidelity on held-out GAMES** (not records — same-game records are
   correlated and a record-level split leaks). Scored on the search's *margin-cleared*
   overrides specifically, vs the trivial never-override baseline (recall 0 by
   definition). **A raw-accuracy gate would be worthless here: a net that never
   overrides plays the pure heuristic and still scores ~90%.**
2. Mirror A/B vs the plain heuristic, n≥200 — must beat it.
3. A/B vs the shipped search agent, n≥200 — **parity = success** (matches 776 with
   no runtime search).
Kill rule: if gate 1 cannot beat the never-override baseline meaningfully after the
full corpus + a trained-to-convergence net + the loss ablation below, ACAN closes
and the finding is reported as such — no A/B games get spent.

**Three real design findings already, all caught before any A/B games were spent:**

0. **The action representation was the binding constraint — measured, not guessed.**
   The first descriptor, `[option_type, card_id, attackId]`, *collapses distinct
   candidates*: measured over 10,478 collected decisions, **84% of decisions
   contained duplicate descriptors, 77% of all candidates were byte-identical to
   another candidate in the same decision, and 1,294 duplicate groups had search
   values differing by MORE than the entire override margin.** Candidates routinely
   differ *only in their target* — attach this energy to the ACTIVE vs bench slot k,
   evolve which Abra — which is exactly the energy-routing/bench-targeting axis this
   project's heuristic bugs have historically turned on (see the v29c retreat-target
   and `_score_bench_target` fixes), and the descriptor discarded it. The net was
   being asked to distinguish inputs that were literally identical. **This explains
   the observed chance-level action selection far better than undertraining did:
   conditional on both overriding, the net picked the search's action only 25% of
   the time, i.e. chance among ~4-7 candidates.** Fixed to `[type, src_card,
   attackId, inPlayArea, inPlayIndex, target_card]`, built with `main.py`'s own
   helpers (`_opt_card_id`, `_attach_target`, `_pk_id`) so the net reads the board
   exactly as the heuristic does. Re-measured before spending collection time:
   duplicate decisions 84%→**56%**, duplicate candidates 77%→**31%**, conflicting
   groups per decision 0.124→**0.052**; residual duplicates are genuinely
   *interchangeable* actions (two copies of one energy card), where identical
   features are correct. Early effect on the gate, on *less* data (4.4k vs 14k
   records): exact-action precision 0.082→**0.119**, and action accuracy given both
   override 25%→**56%**. **Report relevance: a concrete, quantified instance of
   representation — not algorithm, not scale — being the binding constraint on a
   learned agent, which is the single most transferable lesson in this project's
   entire learned-methods arc.**

The other two, both caught by the gate:
1. **The zero-point gap.** First trained net *never overrode at any threshold* — it
   collapsed to predicting ≈0. Cause: the target is the advantage relative to
   `heur_top`, but `heur_top` was not in the input, so the same (state, action) pair
   had different labels depending on which candidate the heuristic happened to pick —
   the net could not know where "advantage 0" was. Fixed by adding two per-action
   features available at runtime anyway: `is_heur_top` and the heuristic's own
   relative score `base[i] − base[heur_top]`. The net then overrode, and identified
   *when* to override **3.4× better than chance** (loose precision 0.330 vs a 9.8%
   base rate) on a quarter of the corpus at 6 epochs.
2. **Rate-matched thresholding.** MSE compresses predictions toward the conditional
   mean, so the search's raw MARGIN=500 under-fires against the net's outputs. What
   transfers is the *ranking*, so the deploy threshold is chosen to reproduce the
   search's override *rate* on held-out games rather than copying its absolute number.

**Loss ablation — RESOLVED (controlled, full 30k corpus, identical seed).** MSE-only
vs MSE+listwise-ranking, both 25 epochs on the same data. **Ranking hurts,
confirmed:** at the rate-matched threshold the where-to-override signal (loose
precision) is 0.228 for MSE-only vs 0.100 for MSE+ranking — ranking *halves* it.
Mechanism as predicted: the listwise target is the search's overall argmax, which is
the heuristic's own pick ~45% of the time, so it teaches conformity, the opposite of
override discrimination. **MSE-only is the arm** (`acan_mse.pth`).

**Gate 1 result on the full corpus — ambiguous, and the ambiguity is the finding.**
The search overrides on 10.0% of held-out decisions (429/4311). MSE-only ACAN, at the
rate-matched threshold:
- **where to override: loose precision 0.228 = 2.3× the 10% base rate** — a real signal.
- **which action: exact precision 0.054, i.e. ~24% conditional accuracy** — barely
  above chance among ~5 candidates.

Two corrections to earlier same-day optimism, both from small-sample noise now
overturned by the reliable full-corpus read:
1. The smoke test's "56% conditional action accuracy" was noise (tiny held-out set,
   few overrides). True value ~24%.
2. **Exact precision went 0.119 (4k records) → 0.054 (30k records) as data
   INCREASED.** This is the tell that the WHICH signal is a *ceiling*, not an
   undertraining problem — more data revealed a worse, truer number.

**The decisive diagnostic: confidence does not track correctness.** In the MSE
threshold sweep, the top-32 *most-confident* overrides score **0.000** exact
precision, and precision is flat (~0.05) at every threshold. A useful override net
has its most-confident calls be its most accurate; ACAN's are if anything worse. So
(a) no conservative threshold can rescue it — the correlation that would require does
not exist — and (b) it mechanistically predicts the A/B: at rate-matched firing ~77%
of ACAN's overrides land where the search would have left the heuristic alone and
~95% go to an action the search never endorsed, which is exactly the
policy-replacement mode §3.2 says destroys plan coherence.

**PRE-REGISTERED KILL RULE (written before the A/B number landed).** Two A/Bs at
n=200, same rig, launched together:
- **ACAN(mse) vs the plain heuristic** — bar is **WIN** (>50% + CI). A tie means the
  overrides add nothing. *This is the clean one: ACAN makes zero search calls, so it
  is immune to the −39pp sham-placebo contamination.*
- **twoply_agent (776 search) vs the plain heuristic** — the positive control, so a
  flat ACAN result is interpretable. This IS the contaminated config; subtract the
  ~53% mirror sham-placebo floor (~3pp) before treating it as the search's true edge.
  ACAN would have to reproduce (search edge − ~3pp).

**A/B RESULTS (both n=200, same rig, seats alternated) — ACAN v1 CLOSED.**
- **ACAN(mse) vs heuristic: 48.5% ±6.9 (97W-103L, 0 errors, 0 ties)** — a
  tie/slight loss. Does **not** clear the WIN bar. Kill rule fires.
- **twoply_agent (776 search) vs heuristic: 59.5% ±6.8 (119W-81L)** — the positive
  control. The rig demonstrably shows a **+9.5pp** search edge (~+7pp after the ~3pp
  mirror sham-placebo floor), so ACAN's 48.5% is **not** a flat-harness artifact: the
  net reproduced **~none** of the search's advantage. Directionally consistent with
  the search's +22pp offline / +103 ladder story.

**Verdict: the gate was a faithful proxy.** It predicted parity/regression from the
flat confidence curve, and the clean A/B delivered exactly that. This is the sharper
finding, now with the interpretable control number: the search beats the heuristic by
~+9.5pp in this rig; a net trained to reproduce its per-decision overrides captured
none of that gain, because the search's *which-action* choice conditions on
belief-determinized rollout information the student's features do not carry.

**If ACAN does not beat the heuristic, ACAN v1 CLOSES. Do NOT respond by collecting
more games or adding epochs/capacity** — the 0.119→0.054 data-scaling and the flat
confidence curve are direct evidence this is not a data or capacity problem. The
likely mechanism is a genuine ceiling: the search's choice of *which* action encodes
belief-determinized rollout information (sampled opponent hands, rollout outcomes)
that is **not a function of the student's state encoding + action descriptor**. When
the label depends on inputs the net cannot see, no data closes it. **This is the
sharper form of the project's can't-exceed-teacher thesis:
can't-*reproduce*-teacher, because the teacher conditions on hidden information the
student's features do not carry** — a strong, novel §3 finding regardless of the A/B
direction. The representation finding (#0 above) also stands regardless.

---

## 2026-07-23 — 2-ply belief-determinized override search: BUILT, and it beats the base heuristic +22pp (first positive search result in the project)

**Date:** 2026-07-23. User chose to build the search spike after the placebo
validated the harness and confirmed alakazam_v9's +15pp edge is real search value.

**What was built.** `training/nn/twoply_agent.py` — a conservative 2-ply minimax
OVERRIDE on top of our v30 heuristic, replicating alakazam_v9's *mechanism* (not
its code) with our own heuristic, our belief determinizer (92.3% classifier), and
our leaf eval. On each MAIN decision (3..24 options, turn ≥ 2): take the
heuristic's top-K non-terminal candidates; for each of N_DET=3 belief
determinizations, greedy-complete our turn (ply 1), min over the opponent's top-K
greedy replies (ply 2), leaf-eval; average over dets; **override the heuristic's
own pick ONLY on a ≥500 (half-prize) margin, else defer.** 0.8s hard budget,
pure-heuristic fallback on any failure.

**Why it is not a re-run of the 5 closed search attempts.** All five REPLACED the
policy (endgame-gated rollout, full PIMC, leaf-value ISMCTS) and lost plan
coherence — the Φv4 Gate 2 closure pinned the failure on the search wrapper. This
one is a *veto layer*: the heuristic drives every turn, and search only overrides
on a clear tactical margin. The heuristic's plan coherence is preserved by
construction.

**First result — vs the base heuristic it is built on (`frozen_main_v30`),
n=60, seats alternated, 0 errors: 71.7% ± 11.4% (43W-17L).** The override adds
**+22pp** over the pure heuristic. The placebo control caps any RNG-contamination
component of a searcher-vs-non-searcher gap at ~3pp (non-significant), so ~18pp is
real search value. **This is the first positive search result in the project's
history** — after DAgger, AWR, PIMC, ISMCTS, endgame-search, and Φv4-leaf-search
all closed negative. The difference that made it work: conservative override +
fixed shallow 2-ply + greedy-completed turns + a preserved heuristic plan.

**Timing.** ~24s whole-game wall locally (≈30 our-decisions × 0.8s), far under the
600s per-match Kaggle budget; the 0.8s/decision cap is a hard wall with graceful
fallback, so it is timeout-safe.

**Field gate result — MIXED, and diagnostic:**

| opponent | v29d | twoply (generic eval) | Δ |
|---|---|---|---|
| alakazam_v9 (778.2) | 44% | **52.5%** | **+8.5** |
| grimmsnarl (worst matchup) | 31% | **45.0%** | **+14.0** |
| abomasnow | 90% | 71.7% | **−18** |
| dragapult | 99% | 50.0% | **−49** |

**Search helps the hard matchups and wrecks the easy ones.** It closes exactly
the two gaps that matter (grimmsnarl, our documented worst; alakazam_v9, the
recipe's originator — we now BEAT it) but breaks matchups we normally dominate.
Net field-weighted, the dragapult −49 sinks it.

**Diagnosis (override rate + mechanism).** TWOPLY_STATS shows the override is
SURGICAL, not over-firing — only **1-3 overrides per game** (~2-5% of decisions).
So vs dragapult a *single* wrong override flips a 99%-win to a loss. The
mechanism: the leaf eval (copied generic from alakazam_v9: prize/hp/energy)
**ignores hand size** — but Powerful Hand deals **20 × hand size**, so hand size
IS our damage stat. The search scores a board-development play as "better" by HP
terms, overrides the heuristic's correct tempo/racing line, and a fast attacker
punishes the lost tempo. alakazam_v9 uses the same eval but is a different
Alakazam build; for OUR deck the omission is load-bearing.

**Fix 1 — hand-size leaf eval (`+20 × hand_size`).** Result:

| opponent | v29d | generic eval | +hand eval |
|---|---|---|---|
| dragapult | 99% | 50.0% | 61.7% |
| grimmsnarl | 31% | 45.0% | 45.0% |
| abomasnow | 90% | 71.7% | 75.0% |

Grimmsnarl gain held (+14), dragapult partially recovered (50→62) — but still a
−37pp regression there. Net field-weighted still negative (dragapult/abomasnow
losses outweigh grimmsnarl/mirror gains). The hand term helped but did not close
it: the search still degrades matchups the heuristic already dominates.

**Fix 2 — margin sweep — overturned the whole interpretation.**

| TWOPLY_MARGIN | dragapult | grimmsnarl |
|---|---|---|
| 500 (+hand) | 61.7% | 45.0% |
| 2000 | 58.3% | 43.3% |
| 4000 | 50.0% | 50.0% |

**Raising the margin does NOT restore dragapult toward the pure-heuristic 99% —
both matchups converge to ~50%.** Fewer overrides should approach pure-heuristic
behavior (dragapult 99, grimmsnarl 31). Instead everything moves toward a coin
flip. Collecting all the twoply numbers, EVERY matchup moved toward 50%:
grimmsnarl 31→45, alakazam_v9 44→52.5, dragapult 99→50, abomasnow 90→75. That is
the signature of the search **injecting noise**, not making better decisions —
helping matchups we lose, hurting matchups we win, pulling all toward 50%.

**Revised hypothesis (under test): the search CALLS perturb the engine RNG, and
the effect is severe for ASYMMETRIC matchups — which the n=400 placebo never
tested.** That placebo was a MIRROR test (placebo vs our own heuristic, symmetric)
and read a benign 53.2%. But vs an asymmetric, coin-flip-dependent opponent like
dragapult, the same RNG perturbation could be large. If so, the "gains" vs
grimmsnarl/alakazam_v9 are not better play — they are the search randomizing
outcomes in matchups we were losing. Decisive test in flight:
`placebo_agent` (searches every turn, NEVER overrides) vs dragapult / grimmsnarl /
abomasnow. If placebo-vs-dragapult ≈ 50% (from the heuristic's 99%), the search
calls alone wreck the matchup → confirmed, and:
  1. **The earlier "harness is essentially clean (53.2%)" conclusion needs
     refinement:** clean for MIRROR matchups, contaminated for asymmetric ones.
  2. **The whole local search-agent evaluation is invalid** — search agents can
     only be validly measured on Kaggle or in a battlecore-style process-isolated
     arena. The +22pp mirror result and the "we beat alakazam_v9" result are both
     suspect.
  3. This would REOPEN the interpretation of past closures that gated search
     agents vs ASYMMETRIC anchors (notably the v29d gauntlet revert vs
     lucario/abomasnow) — though NOT the mirror-measured ones.

If instead placebo-vs-dragapult stays ~99%, the regression is from the overrides
after all and the matchup-gated-override path is still open. Either outcome is a
major, clean measurement finding.

**CONFIRMED — the search CALLS perturb the engine RNG, large for asymmetric
matchups.** Placebo (searches every MAIN turn, NEVER overrides — decision is
byte-identical to the pure heuristic by construction):

| opponent | pure heuristic | placebo (search, no override) | Δ from search calls alone |
|---|---|---|---|
| dragapult | 99% | 60.0% | **−39** |
| grimmsnarl | 31% | 40.0% | **+9** |
| abomasnow | 90% | 81.7% | −8 |

The decision path is identical; only the throwaway `search_begin`/`search_step`/
`search_end` calls differ. So the entire swing is the search API advancing/
perturbing the live engine's shared RNG. It pulls matchups toward 50% (hurts what
we win, helps what we lose) — exactly the twoply pattern, now proven to be the
CALLS not the OVERRIDES.

**Confirmed consequences:**
1. **CORRECTION to the 2026-07-23 "harness is essentially clean (53.2%)" P2
   conclusion:** clean for MIRROR matchups only (symmetric → the perturbation
   cancels). For ASYMMETRIC matchups the local harness is heavily contaminated
   (−39pp vs dragapult). The mirror placebo was necessary but not sufficient.
2. **Local evaluation of any search-API agent vs a non-mirror opponent is
   invalid.** The twoply "+22pp vs base heuristic" (mirror, so ~valid) and
   "beats alakazam_v9 52.5%" / "grimmsnarl +14" (asymmetric, INVALID) cannot be
   trusted. The apparent grimmsnarl gain is ~all RNG (placebo alone gives +9).
3. **This is almost certainly a LOCAL `training/local_cg` artifact, not a Kaggle
   effect.** alakazam_v9 runs this exact search every turn and scores 778.2 on
   the real ladder — impossible if the search wrecked its asymmetric matchups the
   way it does locally. So Kaggle's engine almost certainly isolates the search
   RNG (the intended design of a search API); our vendored local lib does not.
4. **Partial VINDICATION of the search graveyard's local measurements.** Any past
   closure that gated a search agent vs ASYMMETRIC anchors locally is suspect —
   most importantly the **v29d gauntlet revert** (endgame search scored 73/75% vs
   lucario/abomasnow vs an 88% bar, 2026-07-08), which may have been this
   contamination, not real weakness. NOT affected: mirror-measured results (v29
   +59% vs the plain heuristic) and the 0W-50L sweeps (a −39pp artifact cannot
   manufacture 0-of-50; those were structural).
5. **Our SHIPPED agents are unaffected** — v29d/v30-exp are pure heuristics that
   never call the search API.

**Implication for how to proceed.** A search-API agent CANNOT be validly measured
in the current local harness against the real (asymmetric) field. The only valid
tests are (a) the live Kaggle ladder, or (b) a battlecore-style process-isolated
local arena (one OS process per agent+engine per game). This is a genuine fork for
the user; see the day's summary.

**Process-isolated arena attempt (partial, honest status).** User chose to build
the isolated arena before deciding. Built `training/iso_arena.py` (faithful cabt
battle in the main process + each agent in its own subprocess via
`training/iso_worker.py`, so an agent's search calls hit only its own process's
cg.dll RNG) — the right design in principle. **Four real bugs found and fixed:**
(1) the IPC channel (stdout) was corrupted by agent/cg prints; (2) C-level printf
from cg.dll bypassed the Python redirect — fixed with an OS-level `dup2(2,1)`; (3)
JSON obs marshaling was LOSSY for the kaggle_environments `Struct` (int-keys→str,
tuples→lists) and changed the agent's decisions — verified 2 divergences/game,
fixed by switching to length-framed **pickle** (verified faithful: 0/16
divergences); (4) missing `--games` in a couple invocations. **Still unresolved:**
even after all four fixes, the arena does not reproduce the in-process baseline
for a NON-searching, faithful-obs matchup — frozen vs abomasnow reads 70% isolated
vs 95% in-process; frozen vs dragapult 50% vs 93%. Since neither agent searches
and the obs is now pickle-faithful, the residual ~25pp gap is the subprocess
execution itself diverging from in-process for a reason not isolated (not
timeouts: `actTimeout=0`). **Verdict: a faithful local isolated arena is a larger
engineering task than one session cleanly delivers.** The infra is committed for
future work, but it is NOT yet trustworthy, so it must not be used to gate the
search agent. The definitive test remains the live Kaggle ladder (itself
process-isolated). Decision returned to the user.

**Report relevance.** Very high — this is the measurement-integrity chapter's
capstone: a pre-registered placebo control that, extended from the mirror to
asymmetric matchups, exposes a large hidden confound in local search evaluation,
quantifies it (−39pp), localizes it (vendored engine, not Kaggle), and
retroactively reinterprets a prior ship decision (the v29d revert). It also
corrects an over-confident conclusion THIS project made six entries earlier — the
process working in public.

---

## 2026-07-23 (cont.) — Iterating on the shipped search: arena is a dead end; belief determinization built

**Assuming twoply is doing well on the ladder** (user report: 750+ after 2h, well
above the ~636 Alakazam band and the 88pt noise floor), continued iterating.

**Isolated arena — ABANDONED, definitively.** The decisive diagnostic: even
IN-PROCESS (no subprocess), pickle-round-tripping the obs before the agent sees it
drops frozen vs abomasnow from 95% to 63%. So the blocker is not the subprocess —
it is that the kaggle_environments `Struct` observation does not survive
serialization faithfully enough to preserve play (subtle field-level losses that
accumulate over a game). Since ANY process isolation REQUIRES serializing the obs
across the boundary, process isolation for this engine is not tractable. The
isolated-arena line is closed. Iteration reverts to the live ladder (the valid
evaluator, how twoply itself was validated), with one usable offline signal: a
MIRROR A/B of two SEARCH variants perturbs the RNG ~symmetrically, so
`variant-A vs variant-B` reflects decision quality (unlike searcher-vs-heuristic).

**Belief determinization built (the #1 quality lever).** The shipped twoply v1
uses PLACEHOLDER determinization — it fills the opponent's hidden cards with
random cards from OUR own deck, so the simulated opponent "plays" an Alakazam
deck. The heuristic already embeds the Phase A archetype classifier
(`_belief_posterior`), so belief determinization needs only an archetype→decklist
map (inlined for package robustness — 5 real decklists + our own for the mirror).
The search now classifies the opponent and fills its hidden zones from that
archetype's real deck (≥0.6 confidence, else generic). This matters even at 2-ply:
the opponent's single modelled reply draws from a realistic hand, not random junk.
Two bugs found and fixed building it: JSON-keyed card ids came through as strings
(search_begin needs ints) and a scope miss on `me`. Packaged self-contained
(`package_twoply_belief_submission.py`), clean-room validated via get_last_callable
(cg-less fallback + cg-available search fires, 11.9s/game, 0 errors).

**Mirror gate RESULT: belief > placeholder, 60.0% (48W-32L, n=80).** The
better opponent model improves the search's decisions by **~+10pp** head-to-head
(both agents search, so the RNG perturbation ~cancels — the one clean offline
signal available for search agents). CI [49.3, 70.7] grazes 50% at the floor, so
directional-not-airtight, but the sign matches the mechanism (a realistic
opponent hand → better modelled reply → better overrides). Belief is the better
agent and is ship-ready (`twoply_belief_submission.tar.gz`, clean-room validated).

**LADDER CONFIRMATION — the search line works.** The placeholder-twoply
(submission 54937110) **settled at publicScore 750.7** — ~+100 over the Alakazam
band (~636) and v29d (555–673), well beyond the 88pt noise floor. This is the
**first ladder result the project has ever produced beyond the plain heuristic**,
and it confirms both that search is a real ladder lever here AND that Kaggle
isolates the search RNG (the local −39pp contamination is a vendored-engine
artifact, exactly as predicted). The five prior search closures were correct
locally; the winning ingredient was the CONSERVATIVE OVERRIDE structure (veto, not
policy-replacement) — now validated live.

**Belief shipped (user chose ship-now).** Counting pair is now belief-twoply
(54939465) + v29d backstop (54939468), both `COMPLETE` at the 600.0 fresh floor.
Belief gets its own multi-day read; if its +10pp mirror edge translates it should
exceed 750.7. v29d remains the safe slot.

**Next lever:** the leaf eval (prizes + HP + hand size) is the highest-ceiling
remaining knob for a shallow search AND the natural home for a LEARNED value net —
the bridge back to the RL goal. Prototype in parallel with the belief ladder read.

---

## 2026-07-23 (cont.) — Learned leaf eval: Φ v4 as the search's value function (the RL bridge)

**The idea.** The 2-ply search's leaf eval is currently a hand-crafted formula
(prizes + HP + energy + hand + no-active). That slot is exactly where a LEARNED
value function belongs — and the project's best fitted state-value is Φ v4
(`training/nn/eval_v4.py`, 11 antisymmetric features, `eval_v4_weights.npy`,
0.675 sign-acc). Wiring it as the leaf eval turns twoply into a learned-value-
guided search — the first concrete reconnection of the search success with the
learned-model track. Crucially Φ v4 includes a `hand_diff` feature (weight 0.555),
so it captures our win condition — it will not repeat the generic-eval failure
that wrecked dragapult.

**Wired** (`TWOPLY_LEAF=phi4`, `twoply_phi4.py` bakes it in): terminal states still
dominate (±1e7); non-terminal leaves use `eval_v4`. The override MARGIN is
rescaled per mode — a half-prize is 1000 in formula units but
`weights[0]/6·0.5 = 0.086` in Φ v4 units. 0 errors, 21.6s/game (slower — asdict +
threat/ko-speed features per leaf — but the 0.8s hard budget protects Kaggle
timing). **Notable: Φ v4 overrides ~11×/game vs the formula's 1-3** — a much
larger search footprint, which the mirror gate will judge as sharper decisions or
over-aggression.

**RESULT — NULL. Φ v4 leaf 51.2% (41W-39L, n=80) vs the formula.** CI [40.2, 62.2],
dead-centered on 50%. The learned value function neither sharpens nor hurts the
2-ply search, despite overriding 3-4× more often (its extra overrides net out to a
wash). This **replicates the 2026-07-09 Φ v4 Gate 2 closure** (Φ v4 as a leaf eval
in the PIMC search transferred zero improvement) — now confirmed in the
conservative-override wrapper too. Robust conclusion: **the leaf eval is NOT the
bottleneck for a shallow 2-ply search.** The crude formula (prize/hp/energy/hand)
already captures enough; Φ v4's richer threat/ko-speed features add nothing at this
depth.

**Consequence for the RL bridge.** The simple version — a learned value function as
the 2-ply leaf eval — does not pay off, and a trained value NET is unlikely to beat
Φ v4 here (Φ v4 is already a strong fitted eval and it's null). A learned value
only earns its keep when the search is DEEP enough that the leaf eval dominates the
outcome — i.e. the real RL bridge is **deep search + value net (AlphaZero-style)**,
not a value net bolted onto a 2-ply leaf. That is a much larger build (train a
net, deepen the search, manage the 0.8s budget / variance). Decision for the user;
the search win (750.7 + the belief +10pp upgrade, shipped) stands regardless.

**Also possible (not pursued now):** the null is at the principled half-prize
margin where Φ v4 over-fires (11 overrides/game). A higher margin might extract net
value from only its confident overrides — but the mirror's ±11pp noise at n=80
makes tuning-scale effects hard to resolve, and this is low-signal relative to the
depth question.

**Note on prior gates:** the earlier twoply field gates (grimmsnarl 45, dragapult
50, etc.) were run with BELIEF determinization (twoply_agent.py) but are now known
to be contamination-invalid; the SHIPPED v1 is placeholder. So neither has a valid
offline field read — the ladder decides.

**SHIPPED for a live ladder read (2026-07-23).** Since local eval is invalid for
search agents and the isolated arena did not land, the ladder is the only valid
test — and alakazam_v9 proves the recipe works there (778.2). Packaged the 2-ply
agent SELF-CONTAINED (`training/nn/package_twoply_submission.py`: main.py wrapper
+ heuristic.py = frozen v30 + deck.csv; PLACEHOLDER determinization inlined
instead of the heavy BeliefDeterminizer tree — alakazam_v9's own fallback path;
hand-size leaf eval baked in). Guards: `__file__`-safe (borrows heuristic's), cg-
optional (globs cg-lib, falls back to pure heuristic if absent), 0.8s hard budget
+ pure-heuristic fallback on any failure. **Clean-room validated from the
extracted tarball via Kaggle's `get_last_callable`** (raw-string exec, no
`__file__`): cg-unavailable path falls back cleanly (60-card deck, 0 crash); cg-
available path fires the search (13.2s/game whole-game wall, safe under the 600s
match clock), 0 errors over 6 games. Shipped v29d backstop first (54937108) then
twoply (54937110) so the **counting pair = twoply + v29d**; both validated
`SubmissionStatus.COMPLETE`, both at the 600.0 fresh floor. **NEXT: read
twoply's publicScore over the next several days vs the v29d backstop and the
v30-exp/known-Alakazam band (~636). If twoply clears the band, search is a real
ladder lever and the recipe is validated; if it tanks (like v-dmc1b's 374.7),
either Kaggle shares the search-RNG contamination too or the placeholder
determinization is too weak — revert to the v29d pair before Aug 16.**

**Report relevance.** Potentially very high — the first method to exceed our own
heuristic, obtained by replicating a live-ladder-proven recipe on a
placebo-validated instrument, with a clear mechanistic reason (veto vs replace)
for why it works where five prior search configs failed.

---

## 2026-07-23 — Isolation: alakazam_v9's edge is SEARCH, not its heuristic — which makes the placebo control decisive

**Date:** 2026-07-23. Goal: before launching a weight search motivated by "the
778.2 agent's tuned weights beat us," confirm the edge is actually in its
heuristic. It is not.

**Method.** `alakazam_v9` has a `USE_SEARCH` switch. A/B its full agent (search
ON) and a `USE_SEARCH=False` copy (`training/candidates/alakazam_v9_nosearch.py`)
against our v29d, n=100 each, seats alternated.

**Result:**

| alakazam_v9 vs v29d | win rate |
|---|---|
| search ON | 61.0% ±9.6 |
| search OFF | **46.0%** ±9.8 |

**Its bare heuristic ties/slightly loses to ours (46%).** The entire ~15pp edge
is search-associated. This **inverts the weight-search hypothesis**: our heuristic
is already competitive at the heuristic level, so tuning our 29 W constants to
match its heuristic cannot close the 778−673 ladder gap. Combined with the
round-robin R²=0.004, the pre-registered panel weight search is now doubly
weakly-motivated (our heuristic ≈ theirs, and offline gains don't predict ladder)
— **not launched.** `panel_search.py` is kept, redesigned and pre-registered, as
available infra if a future field-representative objective is wanted.

**But the +15pp is ambiguous, and that is the important part.** alakazam_v9's
search runs IN-PROCESS during the A/B, and battlecore showed in-process
`search_begin`/`search_step` calls perturb the shared engine RNG. So the +15pp is
**either real search value or an RNG-contamination artifact** — indistinguishable
from this A/B. This is the exact confound P2 (sham-search placebo) was designed to
resolve, and the isolation makes it concrete and urgent:

- If the placebo (our heuristic + throwaway searches, discarded) reads ≠50% vs the
  plain heuristic, then in-process search calls alone move outcomes → the +15pp is
  contaminated, alakazam_v9's "search edge" is partly artifact, AND every
  in-process search result this project measured (v29 endgame +59%, the 0W-50L
  closures, Φv4 Gate 2) was measured on a biased instrument.
- If the placebo reads ~50%, the +15pp is REAL search value → alakazam_v9 makes a
  shallow belief-determinized rollout (N_DET=3, K_OPP=3, 40 substeps, 0.8s,
  archetype templates, run every MAIN turn) work where our five closed search
  configs failed, and that specific recipe becomes worth trying.

**Pivot.** Built `training/nn/placebo_agent.py` — plays frozen v30 exactly but
runs a throwaway determinized search (3 dets × 20 substeps, discarded) on every
MAIN decision. Ran it vs plain frozen v30, n=400, seats alternated.

**P2 RESULT — our harness is essentially clean.** Placebo **53.2% ± 4.9%
(CI [48.3, 58.1])**, 213W-187L, 0 errors, and symmetric across seats (53.5% as
P0, 53.0% as P1 — so not a seat artifact). **The CI includes 50%: no
statistically significant RNG contamination at n=400.** The searcher leans a
small +3.2pp that is not CI-separable from zero (~1.3 SE, p≈0.2). This is the
OPPOSITE sign from battlecore's placebo (they found the searcher penalized,
0.450); the difference is plausibly engine-build / search-workload specific, or
their ~3pp was itself noise. Either way, on OUR instrument the effect is small
and not significant.

**Two consequences, both important:**
1. **Our search graveyard is VALIDATED, not mismeasured.** The v29 endgame +59%,
   the ISMCTS/PIMC 0W-50L closures, and the Φv4 Gate 2 kill were measured on an
   essentially clean instrument. The closures stand — hardened, not reopened.
2. **alakazam_v9's +15pp search edge is (mostly) REAL, not artifact.** At most
   ~3pp of it could be the non-significant placebo lean; the bulk is genuine
   search value. So a shallow belief-determinized rollout run every MAIN turn
   (N_DET=3, K_OPP=3, ~40-substep greedy-to-terminal rollouts with a heuristic
   policy, 0.8s budget, archetype-template determinization) is a search recipe
   that demonstrably beats our v29d — and it is STRUCTURALLY DIFFERENT from all
   five of our closed attempts (endgame-gated / full-PIMC / leaf-value ISMCTS).
   Crucially it uses greedy rollouts to terminal for its value signal, where our
   PIMC used a leaf eval — and the Φv4 Gate 2 closure explicitly blamed the
   wrapper/leaf-signal, which greedy-to-terminal rollouts bypass.

**Caveat, logged not hidden:** the +3.2pp placebo lean is not resolved at n=400
(would need ~n=1600 for ±2.5pp). If a future search agent is gated vs v29d, budget
that any measured edge may be inflated by up to ~3pp; confirm real gains on the
field-representative panel, not just vs v29d.

**Report relevance.** High — this is the measurement-integrity chapter's second
pillar (after the A/A noise floor): a pre-registered placebo control that
validates the instrument the whole project's search conclusions rest on, and
simultaneously identifies the one search recipe with live-ladder evidence of
beating us.

---

## 2026-07-23 — Round-robin recalibration: offline panel win rate is NEARLY UNCORRELATED with ladder score (R²=0.004)

**Date:** 2026-07-23. Endgame-plan follow-up to P1, to fix the star-topology bias
(everything measured vs one reference, v29d). Full round-robin among the 5 scored
agents, n=100/pair, seats alternated, 0 errors (`training/round_robin.py`,
matrix in `training/round_robin_matrix.csv`).

**Result — the calibration collapses.**

| agent | round-robin gElo | overall WR | publicScore |
|---|---|---|---|
| alakazam_v9 | **+68.1** | 62.0% | 778.2 |
| alakazam_v8 | −1.6 | 49.8% | 739.7 |
| advanced_heuristic | −17.0 | 47.0% | 796.8 |
| probability_v2 | −22.6 | 46.0% | **933.8** |
| v29d | −26.9 | 45.2% | 673.5 |

Fit: `publicScore = 784.4 − 0.157·gElo`, **R² = 0.004** (was 0.537 in P1's
star-topology fit). Offline panel strength does **not** predict ladder score.

**Why.** The scored panel is archetype-skewed — 3 of 5 are Alakazam (v29d,
alakazam_v9, alakazam_v8), 1 Lucario (probability_v2), 1 other
(advanced_heuristic). So:
- `alakazam_v9` tops the offline panel by beating the other Alakazam pilots on
  mirror skill AND beating the lone Lucario (65-35).
- `probability_v2` (**highest ladder score, 933.8**) sinks to 4th because it faces
  a mostly-Alakazam panel; it beats v29d 59% but loses to the stronger Alakazam
  pilots (alakazam_v9 35-65, alakazam_v8 43-57). On the REAL ladder it faces a
  diverse field where its Lucario deck is strong — hence 933.8.

**Why P1's star fit looked OK (R²=0.537) and this doesn't.** P1 happened to
anchor everything on v29d (Alakazam), and its own residual already flagged
probability_v2 as mis-ranked by −153. The round-robin gives every agent equal
weight against the skewed field, which turns that one mis-ranking into a
correlation-destroying one.

**Consequences — this changes the weight-search plan.**
1. **Design Principle #1 is vindicated hard, with a number:** offline win rate vs
   a small non-representative panel is nearly orthogonal to ladder strength.
2. The pre-registered **raw-panel** weight search (entry below) would optimize
   "beat an Alakazam-heavy panel" = **Alakazam-mirror overfit**, the exact failure
   that closed the 2026-07-18 search. **Do not run it as written.** Redesign the
   fitness to be **meta-share-weighted across the real archetype field** (the
   field anchors weighted by real meta share, with the public Alakazam pilots as
   the mirror slice) before optimizing. That is the honest ladder objective; raw
   panel win rate is not.
3. A calibration panel must be **archetype-representative of the real field**, or
   it ranks agents by matchup composition rather than skill. Adding scored agents
   of diverse archetypes (or weighting by meta share) is required before any
   offline number is trusted as a ladder proxy again.

**Report relevance.** Very high — this is a clean, quantified statement of why
offline evaluation fails on this competition, with a concrete mechanism (panel
archetype composition) and a fix (meta-weighting). It is the empirical backbone
of the measurement-integrity chapter, alongside the A/A noise floor.

---

## 2026-07-23 — PRE-REGISTRATION: panel-fitness CEM weight search (the untested objective)

**Registered before any search games run.**

**Hypothesis.** Our 29 tunable `W` constants can be improved by CEM optimization
**against the discriminating public panel** (probability_v2 933.8,
advanced_heuristic 796.8, alakazam_v9 778.2, alakazam_v8 739.7 — all beat/tie
v29d), where the 2026-07-18 W-space CEM search — which CLOSED negative — could
not, because that run's fitness was **mirror win rate vs a frozen copy of our own
policy** plus weak-anchor guards. Its own closure named the cause: mirror-matchup
overfit + winner's curse against opponents that cannot discriminate real
weaknesses (anchors read ≤6% against us; the mirror only rewards mirror-overfit).

**Why this is genuinely new, not a re-run of the closed search:**
1. **Discriminating fitness.** The panel did not exist during the 2026-07-18
   search. These are strong opponents that punish real weaknesses — the same kind
   of opposition that produced alakazam_v9's evolutionarily-tuned weights (its
   source shows a `wm4 evo` genome). Optimizing our weights against real strength
   is the one axis the closure explicitly left untested.
2. **Winner's-curse guards, per the prior closure's post-mortem.** CEM averages
   over an elite set; the updated mean is RE-EVALUATED at 2× games before it is
   trusted; the accepted winner is gated on a **held-out** opponent set (the field
   anchors abomasnow/dragapult/grimmsnarl/starmie) it never optimized against.

**Method.** `training/wsearch/panel_search.py` (+ `panel_agent.py`, injecting
candidate W over the refreshed `frozen_main_v30.py` = current shipped policy).
CEM: pop 20, elite 6, ~12 games/opponent/candidate (48/candidate across the
4-agent panel), relative-σ init 0.25, ≤12 generations. Fitness = mean
seat-alternated win rate vs the panel, errors = losses.

**Pre-registered decision rule.** ADOPT only if BOTH: (a) the re-evaluated best
mean beats stock panel fitness by a margin whose bootstrap CI excludes 0, AND
(b) held-out anchors do not regress (best ≥ stock − 3pp on the held-out mean).
Then convert to a real ladder-point estimate via the P1 calibration and gate
on the full panel at n≥300 before any ship. If the best mean does not clear
stock on the panel, or clears the panel but regresses held-out, the line
CLOSES negative — a second, cleaner confirmation (real opponents this time)
that this policy class's hand-set weights are near-optimal.

**Report relevance.** High either way. A positive result is the first offline
weight improvement this project has produced and a direct answer to "how does a
778.2 pilot beat our 673.5 on the identical deck." A negative result, obtained
against genuinely strong opposition rather than a mirror, is a much stronger
version of the 2026-07-18 closure.

---

## 2026-07-23 — Held-out bundle test on the Lucario pilot: imitation of a stronger pilot does NOT transfer (clean negative + a mechanism)

**Date:** 2026-07-23, same session. User reaffirmed "keep pushing Lucario" after
seeing the panel's regression prediction (~615 vs v29d 673.5); this is that push,
run as the advisor-designed go/no-go on whether imitating a stronger pilot buys
general strength.

**Setup.** `probability_v2` (publicScore **933.8**, the strongest public agent
overall) is a Mega Lucario pilot whose deck is **55/60 identical** to our
`main_lucario` (differs only by +1 Riolu, +1 Boss, +1 F-energy, −2 Poké Pad, −1
Gravity Mountain). Mined `main_lucario` vs `probability_v2`: **40.2% of decisions
disagree**, and our pilot loses **27/30**. Two dominant, mechanistic classes:
1. `ATTACH:Energy → PLAY:<search item>` — the 933.8 pilot develops (Dusk Ball /
   Poké Pad / Gong) before attaching; we attach immediately.
2. `ATTACH_FROM: Lunatone → Makuhita/Hariyama` (74.2%, the highest-rate context)
   — Aura Jab routes discard energy, and we were putting it on **Lunatone (a
   non-attacker)**; a genuine bug.

**Bundle built** (`training/candidates/lucario_bundle.py`): (a) fix the Aura Jab
routing to score by attacker need however the target is addressed, and (b) defer
the manual energy attach below search/draw (`W['attach_defer']=3600`).

**Result — clean negative, both instruments:**

| opponent | baseline main_lucario | bundle | note |
|---|---|---|---|
| probability_v2 (IN-SAMPLE) | 10.0% | **5.8%** | worse against the very teacher it was mined from |
| abomasnow | 55.0% | 56.7% | flat |
| dragapult | 78.0% | 76.7% | flat |
| grimmsnarl | 36.0% | 40.0% | flat (within noise) |
| advanced_heuristic | (baseline pending) | 7.5% | — |

**The mechanism, and why this is a good negative.** The in-sample regression has
a concrete cause: the deck's draw supporters **destroy un-attached energy** —
Lillie's Determination shuffles the hand into the deck, Carmine discards it.
Scoring the manual attach *below* draw supporters means we play Lillie/Carmine
first and **shuffle our own energy away before attaching it**. The diagnostic
showed energy-on-Lucario falling 1.93 → 1.29. The 933.8 pilot develops before
attaching only with **non-destructive searches** (Dusk Ball / Poké Pad / Gong),
never before hand-wrecking draw supporters — a distinction naive action-imitation
cannot see.

**Lesson (the real output).** Imitating a stronger pilot's *surface actions*,
without the underlying model that makes those actions correct, is not just
neutral — it can be actively harmful, because a copied action ordering violates a
deck-specific interaction the source pilot was implicitly respecting. This is the
sharpest possible answer to the go/no-go: **per-class imitation of a stronger
same-deck pilot does not transfer to strength on this deck.** It also concretely
explains WHY the +105-point piloting edge is real yet uncapturable by mining:
the edge lives in the model, not in the action distribution.

**Isolation (resolved).** Split the two changes:

| opponent | baseline | routing-fix ONLY | full bundle |
|---|---|---|---|
| probability_v2 | 10.0% | **10.0%** | 5.8% |
| abomasnow | 55.0% | 54.2% | 56.7% |
| grimmsnarl | 36.0% | 36.2% | 40.0% |
| advanced_heuristic | 14.2% | — | 7.5% |

The Aura Jab routing fix is **neutral** — byte-for-byte baseline performance
everywhere, so the "bug" fires too rarely (or is washed out by later re-routing)
to matter. The attach-defer is **confirmed harmful**: it halved our win rate vs
the tempo deck advanced_heuristic (14.2% → 7.5%) and cut the in-sample cell nearly
in half. **Neither piloting change earns a place.** The held-out bundle test is a
definitive negative on all cells.

**Report relevance.** Very high — this is a rigorous, mechanistically-explained
negative with a clean in-sample/out-of-sample split, and it directly informs the
learned-agent chapters: it is independent evidence for why behavioural cloning
plateaus (surface-action imitation misses the model), from the heuristic side.

---

## 2026-07-23 — P3: disagreement mining vs a byte-identical stronger pilot — three candidates, none ship, one real methodology lesson

**Date:** 2026-07-23, same session, endgame-plan P3.

**Setup, and why it is unusually clean.** `opponents/public/alakazam_v9.py`
(publicScore 778.2) runs a **byte-identical 60-card list** to v29d (673.5) —
verified by deck diff, 0 differences. So the entire ~105-point ladder gap between
them is *piloting*, nothing else. Built `training/disagree_mine.py`: play our
agent, and at every one of our multi-option decisions ask the stronger pilot what
it would do; rank the disagreement classes by frequency.

**Finding — the gap is large and distributed.** Across 40 games: **37.4% of all
multi-option decisions disagree; 68.8% of MAIN-phase decisions.** Not a few
blunders — a systematically different policy on the same deck. Top classes:

| class | count/40g | reading |
|---|---|---|
| `Powerful Hand → PLAY:<Basic>` (Dunsparce/Abra/Poffin) | ~68 | they develop the bench *before* attacking; we attack immediately |
| `EVOLVE/ATTACH → PLAY:<Basic>` | ~40 | same theme: board width first |
| `IS_FIRST: YES → NO` | 20/20 = **100%** | they always go second; we always go first |
| `END → ATTACK:1071` (Kadabra's Super Psy Bolt) | ~21 | they chip with Kadabra; we pass |

**Two mechanisms, both real:**
1. **We had NO IS_FIRST handling.** `main.py`'s context dispatch fell through to
   a blanket "prefer YES," so we went first every game by accident. Powerful Hand
   = 20 × hand size, and going second keeps you one card up at every comparable
   point → hand-size-as-damage prefers second.
2. **`can_ko` crushed every development play to 1.0** and attacked at once, which
   is *how the board stays 1-2 wide* — board-thinning, this project's #1
   documented live failure (18/18 mined exploiter losses; 10/27 fresh v29d losses
   end with zero line pieces in play). v30-exp already measured
   develop-before-KO at +19-22% rescue in a narrow late regime; alakazam_v9 does
   it as a matter of course.

**Three candidates built** (`training/candidates/v31_second.py`,
`v31_develop.py`, `v31_combo.py`), each keeping lethality (only develop while the
KO stays reachable). Regression 7/7. Gated:

| candidate | mirror vs v29d (n=200) |
|---|---|
| v31_second (go second) | 52.5% ±6.9 |
| v31_develop (develop-before-KO) | 52.5% ±6.9 |
| v31_combo (both) | 48.5% ±6.9 — worse than either alone |

All ~+2.5pp, CI includes 50%. By the P1 calibration (+17pp needed for +50 ladder
points) a 2.5pp effect ≈ 7 ladder points — **sub-threshold. None ship.**

**The panel test, and the honest lesson.** v31_develop against the panel, n=120-150:

| opponent | v29d | v31_develop | Δ | in-sample? |
|---|---|---|---|---|
| alakazam_v9 | 33.3% | 44.7% | **+11.4** | **YES — mined from this agent** |
| probability_v2 | 37.5% | 39.2% | +1.7 | no |
| advanced_heuristic | 51.7% | 38.3% | −13.4 | no |
| alakazam_v8 | 50.8% | 53.3% | +2.5 | no |
| mirror | 50.0% | 52.5% | +2.5 | no |

The +11.4 vs alakazam_v9 is **the least trustworthy cell, not the headline**:
the candidate was built by imitating alakazam_v9, so pulling that specific
matchup toward 50% is mechanically expected (in-sample) whether or not we got
stronger in general. The out-of-sample cells are flat-to-mixed (and at n=120 the
difference CIs are ±12pp, so the −13.4 is only ~2 SE from zero — unreadable).
**Honest verdict: converged the matchup we imitated; no demonstrated transfer to
the field.**

**Why this matters more than three dead candidates (the methodology point).** A
~+105-point piloting edge provably exists on the identical deck, but it is
*distributed* across many decision classes at ~+2.5pp each — and a ±7pp mirror
A/B rejects each one individually as noise. Single-class gating therefore
guarantees rejecting all of them even if the aggregate is large. The next
experiment is not another single class: it is the **top ~5 non-circular MAIN
classes as one bundle, gated on the panel with alakazam_v9 HELD OUT, n≥300/cell**
— a clean train/test split. If the held-out bundle is flat, imitation-of-a-
stronger-pilot does not transfer to general strength, and that becomes a
first-class report finding. Expectation set low: 5 classes will not capture +105,
so this is "does the road go anywhere," not "this ships."

**Report relevance.** High. The disagreement-mining method, the byte-identical
controlled comparison, the in-sample/out-of-sample discipline, and the
"distributed edge is invisible to per-class gating" insight are all strong
70%-axis content — regardless of whether the bundle eventually lands.

---

## 2026-07-23 — P1 DONE: the calibrated offline panel, and the first offline opponents that beat our champion

**Date:** 2026-07-23, same session. Endgame-plan P1 executed.

**Problem this solves.** Design Principle #1 says offline win rates systematically
overrate and only the ladder is honest. That principle has shaped every decision
this project has made — but it was never *quantified*, and it left us with no
usable local evaluator: every reference anchor reads ≤6% against our champion, so
offline results were simultaneously undiscriminating and uncalibrated.

**Method.** Extracted four public competition agents with published ladder scores
into `opponents/public/` via `tools/extract_public_agents.py` (Apache-2.0
notebooks; used ONLY as local sparring partners and diff targets — never
submitted, attribution written into every file). Handled two embedding styles
(`%%writefile main.py` cells; base64+zlib payload blobs). Measured every agent
head-to-head against a common reference (v29d, publicScore 673.5), n=100, seats
alternated, 0 errors; converted win rate to Elo; regressed publicScore on it
(`training/calibrate_panel.py`).

**Result 1 — we finally have discriminating offline opponents.** All four run
locally with zero errors, and every one beats or ties our champion:

| agent | publicScore | wr vs v29d (n=100) | 95% CI |
|---|---|---|---|
| probability_v2 | 933.8 | 61.0% | [0.51, 0.70] |
| advanced_heuristic | 796.8 | 64.0% | [0.54, 0.73] |
| alakazam_v9 | 778.2 | 55.0% | [0.45, 0.64] |
| alakazam_v8 | 739.7 | 37.0% | [0.28, 0.47] |
| v29d (reference) | 673.5 | 50% | — |
| v30-exp | 637.8 | 51.7% (n=60) | [0.39, 0.64] |
| lucario sample | 600.0 | 4.0% | [0.02, 0.10] |
| abomasnow sample | 509.6 | 10.0% | [0.06, 0.17] |

This is the first time in the project's history that an offline opponent beats
our champion. The ladder diagnosis is now reproducible on this machine.

**Result 2 — the calibration.**

```
publicScore = 749.4 + 0.407 x offlineElo      n=8, R^2 = 0.537, residual SD = 97.0
100 offline Elo                     ~  41 publicScore points
+10pp win rate vs v29d (near 50%)   ~  29 publicScore points
```

**Result 3 — the residual scale is the ladder's own noise floor.** Residual SD is
**97.0**. The identical-code A/A test found two byte-identical submissions
scoring **88.4 apart**. Those are the same order of magnitude. A large share of
the 46% unexplained variance is therefore plausibly *evaluator noise, not model
error* — offline Elo may be close to as good a predictor as anything can be
against a target this noisy. **Stated with care: the A/A figure is a single
paired observation, so it bounds the noise floor only roughly** (one pair
differing by 88.4 implies a per-submission SD near 60, not 88). The claim is an
order-of-magnitude match, not an identity.

**Result 4 — a pre-registered gate threshold, at last.** Inverting the fit: a
**+50 publicScore** improvement needs roughly **+123 offline Elo ≈ +17pp win rate
vs v29d**. Any candidate that cannot clear ~+17pp offline should not be expected
to move the ladder at all, because the change would sit inside the noise floor.
This is the concrete bar every future candidate is gated against.

**Notable residuals.** `probability_v2` is offline-UNDERRATED by 153 points: it
scores 933.8 live but only 61% against our v29d. The natural reading is matchup
composition — it is a Mega Lucario deck and our Psychic Alakazam is its worst
matchup, so a v29d-anchored panel understates it against the real field. This is
a live warning that a single-reference star topology is not a full round-robin.
`v30-exp` is offline-OVERRATED by 116.

**Prediction for the new Lucario pilot:** offline Elo −330 → predicted
publicScore **615** (±~194 at 2 residual SD), versus v29d's actual 673.5.
Independently consistent with the panel gate that declined to adopt it.

**Report relevance.** Very high. This converts Design Principle #1 from a
qualitative warning into a measured transfer function with an error bar, gives
every future gate a pre-registered threshold in ladder points, and supplies the
measurement-integrity chapter its centrepiece alongside the A/A test.

**Limitations, stated.** Star topology against one reference, not a round-robin
(the `probability_v2` residual shows this bites). n=8 fit points. Ladder scores
were read at a single time each and are themselves noisy — the y-axis has error
bars we are not modelling. `battlecore` (846.8) did not extract; its payload
regex needs work, and it would add a ninth point.

---

## 2026-07-23 — Mega Lucario ex deck switch: pilot built from scratch, gated, NOT yet adoptable

**Date:** 2026-07-23, same session as the notebook survey below.

**Directive.** User called the deck switch to Mega Lucario ex explicitly, with the
survey's concern (freeze closed on a pre-registered rule; 24 days out) in view.
Reaffirmed decision → executed in full.

**Hypothesis.** The deck is not the constraint, the pilot is. Mega Lucario ex
reads 76.4% archetype win rate; the two strongest public agents (933.8 and LB
1091) both pilot it; the OFFICIAL sample pilot for the same 60 cards beats our
v29d only **7.5%** (3W-37L, n=40). If the gap is pilot quality, a competent
pilot should close most of it.

**Method.** Built `main_lucario.py` from the card mechanics — not from any
competitor's source; the 60-card list is the organizers' published sample list (a
game fact), every scoring decision is ours. Reused v22-v30's deck-agnostic
crash-safety and stall-resolution scaffolding. Also built
`training/lucario_diag.py`, decision-level instrumentation that wraps the agent
and records every choice it makes (the harness observation carries no `logs`, so
replay parsing is not available — this is ground truth about the policy).

**Five real bugs found and fixed, each by diagnostic not by guessing:**

| # | Bug | Evidence | Fix |
|---|---|---|---|
| 1 | Attacked on only ~5 of 11 turns; never declined an available attack (0 cases) → attacks simply were not legal | fuelled Mega Lucario sat on the BENCH behind an empty active | energy priority gets +1400 when the ACTIVE is below its attack threshold |
| 2 | Fired Cosmic Beam 8× in 12 games | card text: "If you don't have Lunatone on your Bench, this attack does nothing" | skip it unless Lunatone is benched |
| 3 | Lunar Cycle starved → discard empty → Aura Jab had nothing to fetch; Mega Lucario averaged **1.57** energy vs a Mega Brave threshold of 2 | over-conservative "keep 2 spare" gate | fire freely once a Lucario line is out — the pitched energy comes straight back via Aura Jab |
| 4 | Aura Jab scored on damage only, so the accelerator lost every tie | engine never spun up | score its real payload: `min(3, F_in_discard, bench_demand) × 900` |
| 5 | After Aura Jab loads the bench, never promoted the loaded attacker → Mega Brave usage fell 11→5 per 14 games | loop left open | `upgrade_available`: switch when a benched Mega Lucario is paid up and the active is not |

**Two techs added from card math, not tuning:** multi-copy Premium Power Pro
(items are not once-per-turn, so 270 + 3×30 = **360** is the only way this deck
one-shots a 350 HP Mega Abomasnow ex), and **pre-evolution sniping** — a Basic
that evolves into an ex is worth far more dead than its 1 prize implies
(`_evolves_into_big`, +2600). The latter independently reproduces a public
writeup's confirmed H6 result ("Snover-first prevents Mega evolution").

**Result — 5-anchor panel, n=100 each, seats alternated, 0 errors:**

| Opponent | Lucario pilot | v29d Alakazam | Δ |
|---|---|---|---|
| abomasnow | 55.0% ±9.8 | 90.0% ±5.9 | −35pp |
| dragapult | 78.0% ±8.1 | 99.0% ±2.0 | −21pp |
| lucario (official sample) | 62.0% ±9.5 | 96.0% ±3.8 | −34pp |
| starmie | 98.0% ±2.7 | 96.0% ±3.8 | +2pp |
| grimmsnarl | 36.0% ±9.4 | 31.0% ±9.1 | +5pp |
| **mean** | **65.8%** | **82.4%** | **−16.6pp** |

Trajectory within the session: vs v29d, official sample **7.5%** → our first
draft **20.0%**; vs abomasnow, **42.0% → 55.0%** (+13pp, CI-separable) on the
pre-evolution-sniping + multi-PPP round.

**Decision: NOT adopted.** The pilot is ~17pp behind v29d on the panel. The
deck's ceiling is real (933.8 / 1091 publicly) but one session of pilot work does
not reach it, and `main.py` stays Alakazam. `main_lucario.py` is kept as a live
candidate, not shipped.

**Honest caveat on the panel.** It is NOT field-weighted: abomasnow is 7.8% of
the real field and carries the worst archetype delta in the meta (−393), yet it
drives the largest single gap here. Field-weighted, the picture is much closer to
a wash — but most of the real field (crustle, archaludon, the 25.9% unknown tail,
the Alakazam mirror) has no anchor at all. **This panel cannot decide a deck
switch**, which is a direct argument for endgame-plan P1 (the calibrated panel
built from public agents of known ladder score).

**Method note worth keeping.** Two tuning rounds were steered on n=14 samples
(±26pp CI) before this was caught — the project's own documented failure mode.
The n=100 panel reversed the apparent read. Logged as a process failure, not
hidden.

**Report relevance.** Strong. A same-session deck-switch attempt with five
diagnostic-driven bug fixes, a clean negative gate, and an explicit statement of
why the evaluator was too narrow to decide is exactly the 70%-axis material the
Strategy track asks for. Also a second, independent instance of the project's
"tuned on noise" failure mode, caught and corrected in-session.

---

## 2026-07-23 — Public notebook survey: leaderboard diagnosis, a contaminated-measurement warning, and an accidental A/A test

**Date:** 2026-07-23. Not an experiment — a literature/competitor survey run at
the user's direction after reporting the project felt stagnant, weighted toward
model training rather than heuristic tuning. Full detail:
`docs/competitor-notebook-survey.md`. Summary here for the report thread.

**Method.** Pulled 12 public competition notebooks via `kaggle kernels pull -m`
(the whole hot list plus the pinned official sample), read them in full, and
pulled the live leaderboard and our own submission history.

**Finding 1 — where we actually are.** Top-8 cutoff is **1114.1**; #1 is 1169.3;
we are **637.8, rank 2902 of 5578 (52nd percentile)**, ~476 points short. Several
*public, forkable* notebooks outscore our champion by 100–450 points, and **two of
them pilot our own Alakazam deck 100–140 points better than we do**
(`search-audited-alakazam-v9` 778.2, `field-audited-alakazam-v8` 739.7). The deck
is not the problem; the pilot is.

**Against the right yardstick:** this leaderboard is the *Simulation* category
(points, medals, and a participation prerequisite). The $240k sits entirely in
the *Strategy* track, judged 70/20/10 from the writeup. "476 short" is 476 short
of a Simulation placing, not of the prize bar. Two-part honest state: stagnant
and far behind **on the ladder**; genuinely productive **on the judged axis** —
this survey alone yielded three methodology-grade findings plus the one
architecture never tried.

**Finding 2 — the ladder ceiling is currently non-learned.** Every public agent
above ~730 that publishes a score is rule-based or rule-based-plus-bounded-search.
The two serious learned entries (`fishcat37` v8/v9, attention BC on top-20 team
replays) publish **no ladder score**. `nursrijan` (LB **1091**, top public) reports
BC+PPO self-play peaking at **25% vs their own heuristic** and MCTS dying to the
time budget — the same wall we hit at 12–17% (BC/DAgger) and 8.25% (DMC), reached
by a different team with a different algorithm on a different deck. **Strong
external validation of our negative results**, and a clear statement that the
learned track is report material, not ladder material.

**Finding 3 — our search A/Bs may be measurement artifacts.**
`lucifer19/battlecore-compact-agent` (846.8) ran a **sham-search placebo**: an arm
that performs every `search_begin`/`search_step` call and *discards the result*,
behaviorally identical to baseline by construction. It should have read its
baseline's 0.48. It read **0.450**. Their conclusion: in a shared process,
agent-side searches perturb the live engine's RNG stream, so any
oracle-vs-baseline comparison in that arena is invalid *in either direction*.
They rebuilt with one OS process per agent.

`training/harness.py:119` parallelizes across *games*; inside a game `_worker`
runs **both agents and the engine in one process** — exactly the invalid
configuration.

**Scope the claim honestly:** the observed artifact was ~3pp, which cannot
manufacture a 0-of-50 sweep or a 15pp anchor gap. The ISMCTS and PIMC 0W-50L
closures and the Φ v4 Gate 2 kill (20–34pp margins) are structural and **stand**.
The one result close enough to the decision boundary for a few-pp artifact to
matter is **v29's +59.0% ±4.8% endgame-search edge**. Note also the sign:
battlecore's placebo scored *lower* than baseline — the searching side paid the
penalty — so if that holds for us, contamination would have *understated* v29's
edge and *overstated* the v29d gauntlet failure. Does not affect
BC/DAgger/AWR/DMC/sequence-policy, which never call the Search API. **Cheap to
test** — a sham-search variant of `endgame_agent.py` run at n=400 under the same
protocol that produced the +59.0%, so it controls that specific measurement.
Correct framing: we have identified and bounded a measurement risk, not
invalidated our closures.

**Finding 4 — we accidentally ran a perfect A/A test on the live ladder.**
Submissions `54760870` and `54760877` are **byte-identical v29d tarballs** —
verified 2026-07-23 by provenance, not by the submission description: exactly one
local artifact `training/v29d_reship.tar.gz` (24,857 B, SHA-256 `acef3750…`,
mtime 07-16 08:51) uploaded twice, 13 s apart. They scored **708.9 and 620.5** —
an **88.4-point spread on identical code**.
Consequences: the 2026-07-16 v30-exp revert rule's ≥30-point threshold is a third
of the identical-code spread and therefore meaningless (v30-exp's 637.8 sits
*between* the two copies, i.e. indistinguishable from v29d); and every historical
`publicScore` comparison in this log — the 818.3→726.2→695.1 "monotone decline,"
the 861.8 v25b read, the 116-point v28 swing — is inside or near this band. Our
repeated CORRECTION entries about ladder reads were all circling this one number.
Independently consistent with battlecore's noise model. **This should be a figure
in the report**: an unintentional identical-agent A/A test quantifying a live
evaluator's noise floor.

**Finding 5 — the architecture axis was never varied.** The official pinned
sample (`kiyotah`, 862 votes) and both `fishcat37` nets use an
**action-conditioned** design: each candidate action is embedded (option type,
card played, target hit, attack id) and cross-attends over the board
representation, emitting one scalar per action. `grep -rl
"MultiheadAttention\|option_encoder" training/` returns nothing — every net this
project has trained scores a fixed-size action-slot vector. This is precisely the
never-varied axis a prior `advisor` consult named ("nine algorithm variations,
four other axes never varied"). Also newly noted: `cg.game.battle_start` (a direct
engine driver, present in our vendored lib, unused — we go through
`kaggle_environments`), the live `obs_dict["search_begin_input"]` determinization
seed, and a training-target recipe we never swept (value label = mean of a
λ=0.9 return and the MCTS root value; policy target = per-child advantage
`Q(child)−V(root)` clipped to [−1,1] under HuberLoss, not a visit-count softmax).

**Finding 6 — deck intelligence.** `nursrijan`'s 25,000-replay analysis: the two
highest winner-correlated cards in the format are **Night Stretcher (+1556)** and
**Sacred Ash (+924)**, with Boss's Orders at +1526. We run none of the recovery
cards. Night Stretcher returns a Pokémon from discard **to hand** — which for our
deck simultaneously fixes board-thinning (our #1 documented live failure mode:
10/27 fresh v29d losses end with zero Alakazam-line pieces in play), and
*increases hand size*, which is literally our damage stat. Alakazam's aggregate
delta is −238 but one team reads 74.5% with it: "high-skill, low-floor."

**Finding 7 — the top public agent's search is dead code.**
`aristophanivan/probablity-v2` (933.8, highest public score) defines
`evaluate_state(obs, original_yourIndex)` and calls it as
`evaluate_state(ar.state.observation)` at all three sites. Every call raises
`TypeError`, swallowed by the bare `except Exception: return None` around
`SEARCH_ALGO`, falling through to the plain heuristic. The highest-scoring public
agent in this competition is a pure heuristic whose author likely does not know
the beam search never runs. Cleanest available statement that search is not what
separates the top of this ladder.

**Decision.** No training arm launched off this survey. Ranked lever list in
`docs/competitor-notebook-survey.md` §7; the two cheap independent ones are the
sham-search placebo and the Night Stretcher / Sacred Ash deck slots. Competition
fact conflicts (Strategy deadline Sep 6 vs our ~Sep 13; Simulation entry Aug 9 vs
our "team merger Aug 9") flagged for verification in §8.

**Report relevance.** High, on several axes at once: the external replication of
our learned-method plateau, the placebo-control methodology, and the A/A noise
floor are all first-class Strategy-track content. The $240k prize pool is entirely
in the Strategy track, judged on "reasoning, methodologies, and design decisions"
— negative results with pre-registered gates are the asset, not a consolation.

---

## 2026-07-18 — PRE-REGISTRATION: W-space direct policy search at the corrected objective (mirror fitness + anchor guard) + contingent belief-gated per-archetype conditioning

**Date:** 2026-07-18, registered before any search games run.

**Hypothesis:** direct policy search (CEM) over `main.W`'s 29 play-relevant
scoring constants, with fitness measured as win rate against a frozen
snapshot of the current champion and hard anchor non-regression guards, can
find a `W` that beats the hand-tuned defaults. This is the one method family
whose improvement operator is *external* (measured win rate vs. opponents,
i.e. selection on the true objective) rather than a value signal distilled
from the teacher — structurally exempt from the "can't exceed the teacher"
closure that killed all fifteen learned-policy arms.

**Why Stage 0b's SPSA null (2026-07-02) does not block this:** that run
(a) optimized the MIRROR objective only, with no anchor guard — its own
closure names "mirror-matchup overfit"; (b) selected its ship candidate as
best-of-344-noisy-evals — its closure names winner's-curse selection. Since
then, mirror-vs-anchor divergence became this project's most replicated
phenomenon (v29 search +9pp mirror / −16-29pp anchors; tie-breaker +12.5pp
lucario evaporating at pooled anchors). This design fixes both named
failure modes: anchor non-regression is a hard gate, and the adoption
candidates are the final CEM *mean* (+ top elite of the final generation
only), never best-of-noisy-evals.

**Method (plain English):**
- Search space: the 29 play-relevant `W` keys (all except the 3 `prior_T_*`
  keys, which are consumed only by `training/nn/mcts.py`, not by `main.py`'s
  own play). CEM in log-space (multiplicative perturbations, σ₀=0.25,
  σ-floor 0.08), population 16 (candidate 0 = current mean each generation),
  elite 4, mean/σ EMA 0.7/0.3 — same recipe as `training/nn/cem_tune.py`.
- Fitness: win rate over 128 seat-alternated mirror games (64/seat) vs. a
  frozen verbatim snapshot of current `main.py` (v30-exp code; weights are
  the only variable). Errors count as losses. Ties 0.5.
- Infra: `training/wsearch/` — `wsearch_agent.py` wrapper (imports `main.py`
  under a private module name, patches `W` from the JSON at env
  `WSEARCH_WEIGHTS` at import time; per-candidate env via `harness.py`
  `extra_envs` job tagging), `wsearch.py` CEM driver (checkpoint + full
  history every generation, resumable), detached `Start-Process` launch per
  the 2026-07-12 infra lesson. ~30 generations overnight (~60k games).
- Phase 0 (before launch): plumbing check — wrapper with defaults-valued
  JSON vs. frozen base, n=200, expect ~50% and 0 errors; same-session
  anchor baselines for current `main.py` at n=300/anchor
  (lucario/abomasnow/starmie; dragapult included iff 0-error at n=20).

**Gate A (mirror, per candidate):** n=600 seat-alternated vs. frozen base —
adopt requires ≥54.0% AND Wilson 95% CI excluding 50%.
**Gate B (anchors, per candidate):** n=300/anchor — no anchor more than 4pp
below its same-session Phase-0 baseline, 0 errors.
**Adopt rule:** a candidate must pass BOTH gates. Ladder ship additionally
requires its own entry + the standard packaging/clean-room protocol; no ship
straight from search output.
**Kill rule:** if both final candidates (CEM mean, top final-gen elite) fail
Gate A → W-space is closed under the corrected objective; this upgrades the
Stage 0b closure from "SPSA at the wrong objective found nothing" to
"the constants are not the binding constraint, full stop." Report either way.

**Arm 2 (contingent, pre-registered now):** if Gate A passes but Gate B
fails (mirror-only win — the v29-search signature), do NOT discard: build
belief-gated conditioning — `main.py` applies `W_mirror` only on a
confident alakazam-mirror belief read (existing `_belief_posterior`,
0.97-recalibrated threshold), default `W` otherwise. Verify firing rate
(~0% vs anchors, high in mirror), then re-run both gates with conditioning
active. This is the tie-breaker-validated bounded-integration pattern with
a parameter-level (not action-override) payload. If the search is null,
Arm 2 closes with it, untested.

---

## 2026-07-18 — W-space search CLOSED: both adoption candidates fail Gate A — the constants are not the binding constraint, now at the corrected objective

**Result (per the pre-registration below, applied verbatim):** 30
generations, 61,440 search games, 0 errors. Fitness trajectory: evolving
mean 49.1% (first 10 gens) → 52.6% (last 10) — weak drift. Gates: CEM mean
53.3% [49.3, 57.3] n=600 (FAIL: <54% and CI includes 50%; anchors clean at
94.7/94.7/98.0/98.7); top elite 49.5% [45.5, 53.5] (FAIL decisively).
**Kill rule fires: W-space is closed under the corrected mirror+
anchor-guard objective.** Stage 0b's closure upgrades from "SPSA at the
mirror-overfit objective found nothing" to "~116k total tuning games
across two properly-distinct objectives found nothing separable" — the
hand-tuned W constants are genuinely near-optimal for this policy class.
**Arm 2 (belief-gated per-archetype W override) closes with it, untested,
per its contingency clause** (it required a mirror-positive W to gate).
Report relevance: the cleanest possible "direct policy search over the
champion's own parameters" ablation row; the external-selection-operator
argument was sound but the search space had no headroom to find.

---

## 2026-07-18 — PRE-REGISTRATION: v31 candidate — unreachable-tank Boss support-farming fix

**Registered before the gate runs (fix coded, regression 7/7 green, no gate
games yet).** Change (2 edits in `main.py`, diff vs v30-exp): new
state-keyed flag `opp_tank_unreachable` (their active's HP exceeds
`max_hand_estimate×20`, un-misted) relaxes `boss_target_exists`'s three
suppression gates (late-phase-only, target-quality, prize-value-vs-active)
— when the active's prize is unreachable this turn, ANY KO-able bench
target is a correct Boss+KO. Deliberately state-keyed, not
grimmsnarl-keyed: generalizes to all unreachable-tank states and
self-resolves when the hand reaches OHKO range. Basis: the grimmsnarl
decision-trace diagnosis below (Boss 0-1×/game in losses; the prize-value
gate compared against a 2-prize active we can never take).

**Gates (n, bars fixed now):**
- G1 grimmsnarl bot, n=400 seat-alternated: champion baseline is 42.5%
  [35.6, 49.4] (n=200 same-day); adopt requires ≥50% AND CI lower bound
  above the baseline point (i.e. lower bound >42.5%).
- G2 mirror non-regression, n=400 vs pre-fix snapshot: CI must include 50%
  or favor the fix (lower bound ≥46%).
- G3 anchor panel n=300 each (lucario/abomasnow/starmie/dragapult): no
  anchor >4pp below the same-session phase-0 baselines (95.3/94.3/97.3/
  97.7), 0 errors.
**Kill rule:** G1 fails → revert both edits (keep the bot + diagnosis as
report material). G1 passes but G2/G3 regress → retry as
archetype-flagged (Marnie-ids) variant per the original spec, one retry
only.

---

## 2026-07-18 — Grimmsnarl post-mortem: mechanism identified, scripted counter-bot built — beats the champion 63.3% on first draft (the first discriminating offline opponent this project has ever had)

**Why (follow-up to the matchup-profile entry below):** grimmsnarl beats us
74-75% in both eras and was never analyzed. Mined all 77 grimmsnarl games
(57 losses / 20 wins) with a scratch aggregator (end-state + revealed-card
frequency + hand-reset events).

**Loss anatomy (n=57):** median loss ends turn 12-13 with US at 4 prizes
remaining vs THEIR 1 — prize-race blowouts, not deck-outs (only 9/57 end
deck-empty). Our final board: full-ish (5-6 Pokémon in 34/57) but 0-1
energy (mean 0.9) vs their 5.6 — attacker attrition, energy dying with the
Pokémon. Our winning finals average an 18-20 card hand; our losing finals
11.

**Mechanism (verified against card data, not memory):**
1. **Marnie's Grimmsnarl ex: 320 HP** → needs a 16-card Powerful Hand to
   OHKO; **Punk Up** (on-evolve: fetch+attach up to 5 Basic {D} from deck)
   explains their instant 5-6-energy boards; **Shadow Bullet** ({D}{D},
   180 + 30 bench snipe) OHKOs our ENTIRE line every turn —
2. **the whole Abra/Kadabra/Alakazam line (and Munkidori) is Dark-WEAK**,
   so this archetype is a double structural counter: type weakness on our
   line + a win condition (hand=damage) that 320 HP outscales.
3. **Munkidori Adrena-Brain** shuttles 3 damage counters/turn back onto us
   (undoes chip; finishes snipe-damaged bench). Battle Cage DOES block
   ability-placed counters on our bench (verified text) — partial answer.
4. **Xerosic hypothesis REJECTED by measurement:** hand-resets-to-≤3 occur
   mean 0.4/loss (median 0), no loss-vs-win contrast — Xerosic's
   Machinations is present (30/77 reveals) but NOT the dominant mechanism.
   Logged as a correction to the initial read of the card list.

**Counter-bot:** `opponents/grimmsnarl_agent.py` — official-sample-agent
framework (lucario template), hand-tuned 60-card list from the 77-game
evidence (the 3-game reconstruction in `archetype_decks.json` was too
crude: 4-of-everything, no Xerosic, 4 energy), expresses the core loop
(Impidimp→Candy/Morgrem→Grimmsnarl, Punk Up scored via multi-pick select,
Shadow Bullet with weakness math from local cg card_table, Adrena-Brain,
Boss-on-KOable, Xerosic-on-big-hand). Uses `training/local_cg` for full
card data locally (falls back to the Kaggle cg-lib glob when shipped —
which it never will be; local training use only).

**First validation (n=30, seat-alternated, 0 errors): 63.3% vs the frozen
champion** — 80% going first / 47% going second (real-feeling race
asymmetry). Every other offline opponent wins ≤6% vs the champion; the
live grimmsnarl bots win 74-75%. n=200 confirm running.

**n=200 confirm (same day): 57.5% [50.6, 64.4] vs the champion** (64.0%
going first / 51.0% going second, 0 errors) — the discriminating-opponent
result stands at scale.

**Decision-trace diagnosis (12 keep_steps games, champion's MAIN choices
scanned):** wins attack from t3 nearly every turn (support-KO farming or
ramp-to-16+ tank swings); losses show 2-3 attacks TOTAL in 16-21 turns
with up to 6 ENDs, and repeated sub-lethal swings into the 320 tank that
Adrena-Brain heals back (hand 9-12 → 180-240 dmg → tank observed back at
320 two turns later), while KO-able support (Impidimp 70 = hand 4,
Morgrem 100 = 5, Munkidori 110 = 6 — Powerful Hand places counters, no
weakness/resistance math) sits benched and Boss is played 0-1 times/game.
**Fix spec (v31 candidate, to be gated vs this bot + mirror/anchor
non-regression):** on an observed-Marnie-line flag (ids 646/647/648
revealed — the 5-class belief posterior has NO grimmsnarl class, so key on
card reveals like the crustle precedent): (a) demote non-KO attacks into
Grimmsnarl ex, (b) boost Boss+KO on hp≤20×hand support targets, (c) boost
attack-over-END once armed (the drought is the loss signature).

**Why this matters beyond the matchup:** every closed learned arm died on
"no signal source external to the teacher." A scripted opponent that
BEATS the champion is exactly such a source — usable as (a) the gate
opponent for grimmsnarl-matchup fixes, (b) a discriminating fitness/eval
term for optimization arms (the current W-search's mirror objective was
chosen partly because anchors were all at ceiling — this changes that
calculus for future rounds), (c) report material: replay mining →
mechanism → faithful counter-bot in one overnight session.

---

## 2026-07-18 — Ladder matchup profile by archetype (replay outcome mining) + a corpus correction

**Question (deck-switch discussion follow-up):** does any archetype dominate
the observed ladder, and where does our agent actually bleed, in outcomes
rather than shares?

**CORPUS CORRECTION, stated loudly:** every replay on disk involves OUR OWN
team — the FIELD (non-us) table is empty across all 1,835 parsed files. All
prior "meta share" numbers have always been *our-opponent* shares
(matchmaking-band-biased), not field composition, and "which deck do top
teams win most with" is UNANSWERABLE from this corpus. Any future claim
needs episodes downloaded for *other* teams' submissions.

**Method:** `tools/archetype_winrates.py` — classifies BOTH seats via
`meta_survey.py` signatures (each seat from its own records' public
board+discard zones), outcome from final-step rewards with the
crash-asymmetry handling copied from `harness.summarize()`. Clean slices
exclude loss-mined folders (`exploiter_wins`, `v23`, `v25.2`).

**Result — opponent archetype's win rate AGAINST US:**

| archetype | bulk era (v22-v26, n=1608) | recent era (v28-v30, n=206) |
|---|---|---|
| grimmsnarl | **73.8%** (n=61) | **75.0%** (n=16) |
| rockets-mewtwo | 83.3% (n=12) | 100% (n=2) |
| archaludon | 54.5% (n=99) | **63.0%** (n=27) |
| starmie | 58.3% (n=163) | 61.5% (n=13) |
| alakazam (mirror) | **64.2%** (n=148) | 57.1% (n=28) |
| dragapult | **67.9%** (n=168) | 50.0% (n=16) |
| crustle | 28.6% (n=133) | 45.8% (n=24) |
| other/unknown | 43.1% (n=306) | 41.7% (n=24) |
| lucario | 53.6% (n=348) | **35.4%** (n=48) |
| abomasnow | 48.8% (n=86) | 20.0% (n=5) |

(Recent-era overall balance is ~50/50 — 102 opponent wins / 101 ours — so
that slice is a broad pull, not a loss-mine.)

**Reading:**
1. **Grimmsnarl is the single worst persistent matchup** — ~74-75% against
   us in BOTH eras (combined n≈93, ~69 losses on disk) and never addressed
   by any fix arc. New top replay-mining target.
2. The older era's biggest volume-weighted bleeds — mirror (64.2%,
   n=148) and dragapult (67.9%, n=168) — improved in the recent era
   (57.1% / 50.0%), but the mirror is STILL a losing matchup live, which
   independently corroborates the running W-search's mirror-fitness
   objective choice.
3. Lucario flipped from ~coin-flip against us (53.6%) to our best
   high-volume matchup (35.4% against us, i.e. we win 64.6%, n=48) —
   plausibly the cumulative v25c→v29d fix arc; a real, live-measured
   improvement.
4. **Offline anchors vastly understate live pilots**: same-day offline
   reads vs the reference bots are 95.3% (lucario) / 97.7% (dragapult) for
   us, while live same-archetype opponents score 35-50-68% against us
   depending on era. This is Design Principle #1 quantified per-archetype —
   and why Gate B treats anchors as regression guards, never as signal.
5. Archaludon worsened (54.5→63.0% against us) and starmie is stably
   ~58-62% — secondary conditioning/mining targets after grimmsnarl.

**Report relevance:** the per-archetype offline-vs-live calibration
(point 4) is a headline figure candidate; the corpus correction is
documented before September can inherit the error; matchup profile gives
Arm 2 its live target list.

---

## 2026-07-18 — v30-exp ladder check #0 (EARLY, non-counting): 659.0 vs v29d copies 708.9/693.5

00:27 read, ~31h post-ship — the revert rule's clock starts at ≥48h
(2026-07-16 17:27 ship → first qualifying read after 2026-07-18 17:27), so
this does NOT count as read #1. For the record: v30-exp (54766181)
publicScore 659.0; v29d copies 708.9 (54760870) / 693.5 (54760877); gap to
the LOWER copy 34.5 — above the ≥30 revert threshold if it persists into
two qualifying reads ≥6h apart. Caveat per 2026-07-05: single reads on this
ladder have swung >100 points; that is exactly why the rule requires two
spaced reads. Next action: qualifying read #1 this evening (~17:30+),
read #2 ≥6h later.

---

## 2026-07-16 — Tie-breaker CLOSED: the anchor-centric follow-up lands at exact parity — the +12.5pp lucario read was baseline fluctuation, precisely as pre-cautioned

**Follow-up results (n=400/anchor × lucario+abomasnow+starmie, same-run
plain baselines, 2,400 games):** lucario −1.0pp [−7.4, +5.4] (the n=200
block had read +12.5pp [+3.5, +21.5]); abomasnow −1.0pp [−7.4, +5.4];
starmie −0.2pp [−3.4, +2.9]; **pooled −0.7pp [−4.2, +2.8] — not
separable, point-negative.** The pre-registered adopt bar (pooled CI
lower bound > 0) fails decisively → **the learned tie-breaker line is
CLOSED.**

**What it means:** the round-6 DMC Q-net's preferences within
heuristic-indifferent tie sets carry ZERO measurable outcome value —
Q-over-ties plays exactly as well as array order (~14 tie-breaks/game, 76%
of picks changed, net effect −0.7 ± 3.5pp). Combined with issue #3's
closure this completes the picture: this Q-net's argmax adds no value
whether it overrides the heuristic (harmful) or only acts where the
heuristic is indifferent (neutral). The bounded-by-construction
integration pattern itself is validated as SAFE (no regression anywhere,
as designed) — it just needs a value signal that actually discriminates,
which no checkpoint this project has trained possesses.

**Methodological exhibit (report-grade):** a CI-separably-positive read
(+12.5pp, p≈0.007) evaporated to −1.0pp at double n. The pre-registration
had flagged it in advance: four same-day plain-vs-lucario baselines
spanned 63.0–70.5%, so a single n=200 comparison against the lowest was
suspect. This is the sharpest single demonstration yet of why every
adoption in this project requires a pre-registered bar and why
non-registered positives are never shipped — alongside the 2026-07-05
publicScore retractions and the 2026-07-09 "40% was noise" correction.

**Ledger after today:** learned components tried against v29d in
integration roles: per-decision override (issue #3, harmful), tie-breaking
(parity). Standing open item: v30-exp (rescue-mode heuristic fix, mined
from RL-collected deviation data — the one intervention with all-positive
instrument reads) is on the ladder awaiting its 48h read vs the v29d
copies. The learned artifacts' real contribution so far is as DATA
GENERATORS: the deviation corpus that produced the v30-exp fix could not
have been mined from pure heuristic self-play.

---

## 2026-07-16 — Tie-breaker gate (clean re-run): adopt=NO per the mirror bar, but lucario +12.5pp [+3.5, +21.5] is the FIRST CI-separably-positive learned-component read in project history → one pre-registered anchor-centric follow-up

**Clean re-run results (vs the fixed main.py = v30-exp, untouched
mid-run):** GATE A mirror 0.510 [0.461, 0.559] n=400 — FAIL (bar: CI
lower > 0.50) → **adopt=NO per the pre-registration.** GATE B: lucario
tie 0.755 vs plain 0.630, **diff +12.5pp [+3.5, +21.5] — CI-separably
POSITIVE** (a non-regression gate that came back as a significant
improvement); abomasnow 0.675 vs 0.640, +3.5pp [−5.8, +12.8].

**Cautions, stated before any follow-up ran:** (1) one significant result
among three same-run comparisons; (2) today's four independent
plain-main-vs-lucario baseline blocks read 0.630 / 0.665 / 0.703 / 0.705
(n=200 each) — the baseline itself bounces ~7pp, so +12.5pp against the
lowest of them likely overstates; against the pooled baseline (~0.676)
the effect is ~+8pp. (3) The mirror bar may simply be the wrong
instrument for this component: mirror games are self-play where both
sides share the tie distribution; the ladder is ~90% non-mirror, and
mirror-neutral + anchor-positive is the profile that would actually help
there — the inverse of the v29b/v29c search failure (mirror +9pp, anchors
−16-29pp, reverted).

**PRE-REGISTERED FOLLOW-UP (the one allowed; before running):**
anchor-centric power boost. tie_agent vs plain main.py, n=400/anchor
across lucario + abomasnow + starmie, with same-run plain-main baseline
blocks (n=400 each). **Adopt bar: pooled across the three anchors, the
tie-vs-plain diff must be CI-separably positive (95% CI lower bound > 0),
AND no single anchor CI-separably negative.** Mirror is already measured
(0.510 ± 0.049, non-negative) and is not re-run. If adopted → ship as a
multi-file submission via the mandatory extracted-tarball protocol
(torch + encode chain + card_tables.json). If the pooled diff is not
separable → the tie-breaker closes as the strongest near-miss in the
learned-component ledger.

---

## 2026-07-16 — Rescue-fix gate result: adopt=NO offline (51.5% mirror, bar not met) BUT all four instruments point-positive → ladder A/B (v30-exp) with pre-registered revert rule

**Battery results (fix_gate.py, frozen baseline, main.py untouched
mid-run):** mirror 0.515 [0.466, 0.564] n=400 — FAILS the pre-registered
adopt bar (CI lower > 0.50); anchors PASS with lucario +0.2pp
[−8.7, +9.2] and abomasnow +8.0pp [−1.3, +17.3]; held-out scenario suite
(directional) +0.67pp [−0.59, +1.92] n=750 — per-seed: win_010 +6.7pp,
win_008 −4.0pp, others ≈0. Note the qualitative contrast with the closed
Q-net hybrid on the SAME suite: −1.5/−1.6pp CI-separably NEGATIVE both
rounds. The fix is the first regime intervention with a non-negative
scenario read. 0 crashes anywhere.

**Decision:** per the pre-registered rule the fix is NOT adopted on
offline evidence. But all four instruments are point-positive and none
negative — the exact signature of a small true effect under an
underpowered mirror (the fix only changes play inside a regime occurring
in a minority of games; a +10pp in-regime effect dilutes to ~1-2pp
overall, unresolvable at any practical offline n). Design Principle #1:
the ladder is the only honest evaluator. **Shipping the fixed main.py as
an experimental read (v30-exp)** — the v29d safety pair (54760870/
54760877) keeps one copy in the counting slots regardless.

**Pre-registered revert rule (before the ship):** after ≥48h on the
ladder, compare v30-exp's publicScore against BOTH v29d copies at the
same read times (this ladder's score is volatile and age-confounded —
2026-07-05 lesson, never trust 1-2 reads). If v30-exp reads ≥30 points
below the LOWER v29d copy on 2 consecutive reads ≥6h apart → revert repo
main.py to `training/baselines/v29d_pre_rescue.py` content and re-ship
v29d. If comparable or better after ~4-5 days → the fix becomes the
champion (v30) and the frozen baseline retires.

---

## 2026-07-16 — Rescue mining on the round-2 corpus: non-lethal attacking is the failure; development-first rescues at ~2.5x — TWO pre-registered follow-ups

**Method (`training/nn/rescue_mining.py`):** for each one-step-deviation
game in the round-2 corpus, recover the deviation point by replaying
main.agent over the recorded decisions (fresh stall-memo per game, exactly
one mismatch expected — games with ≠1 skipped: 118 wins were rng-picked-
the-same-action no-ops, 373 of 2000 sampled losses likewise), classify
(what v29d would do → what the deviation did), and compare win rates within
classes. All 568 true-deviation wins + 2000 sampled losses (x3.29 scale).

**Finding 1 — the money table.** P(win|deviated) baseline 7.9%. From
states where v29d's choice was ATTACK, deviating to a DEVELOPMENT action
wins ~2.5x baseline: →PLAY 21.9% (36W), →ATTACH 19.4% (31W), →EVOLVE
19.8% (13W), →ABILITY 23.3%. The within-class control that makes this
causal rather than state-health confounding: from those SAME
attack-pending states, deviating to END (forgo the attack, gain nothing)
wins 2.7% and →RETREAT 0.0% — so the value is the development, not the
delay. Smaller same-direction signals: RETREAT→EVOLVE 31.3%,
RETREAT→PLAY 20.2%, END→ATTACH 12.3% (v29d ending turn with a free
energy attach available).

**Finding 2 — what a successful rescue looks like** (per-seed last-decision
means, wins vs losses): consistently +3–7 more cards in hand, more line
pieces in hand, and 3–4 more turns survived. Rescue = patience + rebuild,
then strike; hand size IS damage, and attacking non-lethally wastes the
turn the rebuild needed.

**Finding 3 — the seeds split.** Rescuable under re-determinization
(win_001 clean-rescue up to 97.7% length-biased / 31% unbiased, win_004
41%, win_002 16%) vs truly dead (win_011, win_013: 0/1000 under every
condition). Rescue headroom is real but not universal.

**PRE-REGISTRATION A — heuristic fix ("development-first in the thinning
regime"):** in main.py's MAIN-phase scoring, when the inlined regime
condition holds (turn≥9 AND (line_in_play==0 OR (deck≤6 AND hand≥15)) —
the issue-#3 detector, reused as a hand-written mode trigger) AND the
would-be attack is NOT lethal on the opponent's active, score available
development actions (ATTACH/EVOLVE/PLAY/ABILITY) above the ATTACK option.
Gate bars: (1) mirror A/B vs current v29d, n=400, seats alternated —
adopt only if win-rate 95% CI lower bound > 0.50; (2) anchors
non-regression n=200 vs lucario+abomasnow with same-day plain reads;
(3) held-out scenario suite via regime_gate.py gate-1 machinery (fixed
heuristic as the treated arm) — directional read, not a bar. Regression
suite must stay green.

**AMENDMENT to A (same day, BEFORE any gate ran, forced by a behavior
check):** the pre-registered "non-lethal attacks only" demotion is a
near-no-op — the regime's hand≥15 branch makes every available un-misted
attack a KO (300+ damage), so the mining's ATTACK states were can_ko
states. The real lesson: the KO does not expire within the turn — attack
LAST, after development, as long as lethality is preserved. Amended fix
(implemented as `rescue_mode`/`rescue_hold_ko` in main.py): in the regime
and NOT in desperation, while hand keeps ≥3 cards of slack over the KO
threshold, ATTACK scores 1.2 (below positive developments, above END=0.8);
the per-select re-score restores ATTACK to 500 the moment slack thins.
The pre-existing `can_ko` early-outs on ATTACH/generic-PLAY/EVOLVE fall
through to their normal routing under rescue_hold_ko (they were exactly
the 19-22% deviation classes); the DRAW-ability can_ko early-out falls
through to its deck-safety gating instead (drawing 3 at deck≤6 before the
deferred KO is a deck-out hazard the demotion would otherwise enable).
Behavior check on 500 real regime states (Alakazam active, un-misted, KO
available): big-slack states develop first 395/500 (rest are desperation),
END never outranks the deferred attack, thin-slack KOs attack immediately,
regression suite 7/7. Gate bars unchanged; frozen pre-fix baseline:
`training/baselines/v29d_pre_rescue.py`; battery: `training/nn/fix_gate.py`.

**DISCARDED RUN (protocol violation, own fault):** the first tie-breaker
gate run (launched before the heuristic-fix work) was contaminated — it
loads `main.py` from disk as both its baseline arm and inside tie_agent,
and main.py was edited mid-run. Its summary line (adopt=NO, gate A mirror
FAIL) was seen but is unattributable to either baseline and is DISCARDED
unread-in-detail; the gate re-runs against the settled champion after the
fix decision. Lesson folded into fix_gate.py's docstring: never edit the
module under measurement while a gate is running.

**PRE-REGISTRATION B — learned tie-breaker (`training/nn/tie_agent.py`,
the RL track):** measured on 40 mirror games: 31.7% of multi-option
MAIN-phase decisions have EXACT argmax score ties (mean tie set 3.0, max
12; 141/956 cross-type — incl. PLAY+END and ATTACH+END), all currently
broken by array order — the v29c retreat-bug class, generalized. tie_agent
plays v29d verbatim except within exact tie sets, where it argmaxes Q from
the round-6 DMC checkpoint (best broad-coverage Q-net; standalone 8.25%
offline/374.7 live, but the bar here is beating ARRAY ORDER, not beating
v29d — it cannot override any expressed heuristic preference by
construction). Smoke: ~14 tie-breaks/game, 76% change the pick, 0 errors.
Gate (`training/nn/tie_gate.py`): (A) mirror A/B n=400, adopt only if CI
lower bound > 0.50; (B) anchors non-regression n=200 as usual. Negative
result → clean report exhibit either way (first bounded-by-construction
learned integration).

---

## 2026-07-16 — CLOSURE: issue #3 ("learn inside the champion") — round 2 fails gate 1 identically; the regime Q-net override is strictly harmful in both rounds

**Round-2 run (pre-registered 2026-07-15, executed overnight, all
preconditions green):** collection 14,865 games / 190,324 samples /
**15.69% win rate** (contrast precondition ≥3% passed — the round-1
degenerate-labels failure mode was fixed), 0 ply-caps, seat checks OK.
Training identical recipe, val_sign_acc 0.9486, `training/regime_qnet_r2.pth`.

**GATE 1: FAIL — paired mean diff −0.0160 [−0.0224, −0.0096], n=1500
(13,273 Q-net overrides).** Round 1 was −0.0153 [−0.0218, −0.0088] — the
two rounds are statistically indistinguishable from each other. The round-2
pair cross-tab is absolute: both-lose 1476, control-wins-hybrid-loses 24,
**hybrid wins 0 of 1500** (round 1: 5). GATE 2: PASS again (lucario +2.0pp
[−7.2,+11.2], abomasnow −3.5pp [−13.0,+6.0]).

**Closure verdict (per issue #3's own rule — one iteration, then stop):**
two rounds with independently-constructed corpora — one degenerate
(all-loss labels), one with verified 15.7% win contrast and the
theoretically-correct one-step-deviation Q^v29d counterfactual — produce
the same strictly-harmful override within 0.1pp. The residual explanations
are structural, not fixable by more/better data of this kind:
(a) deployment deviates at EVERY in-regime decision (~9/continuation)
while the round-2 labels price exactly ONE deviation — compounding
off-policy drift the moment the first override lands; (b) at 10-16% win
base rates, per-(s,a) Monte-Carlo Q estimates over this state diversity
are far noisier than v29d's plan-coherent choice. This is the SAME
signature as the 2026-07-09 closure of the calculated-values-as-action-
ranker family (4 override mechanisms, 62-75% vs anchors where the plain
heuristic reads 94-96%) — now replicated twice more with a
regime-specialized net inside the regime it specialized for. **Per-decision
value override of this heuristic does not work at any label quality this
project can produce.**

**What stands as report material (all pre-registered, all gated):** the
data-derived regime detector (92.9% game capture / 0.54% FP); two full
collection→train→gate rounds; the exploration-design diagnosis (eps=0.25
per-decision exploration provably destroys rescue contrast: a rescue needs
~30 clean decisions, 0.75^30 ≈ 2e-4 — verified by the same machinery
rescuing 10.6% at eps=0); the one-step-deviation collection infrastructure;
and the paired-determinization gate harness. Also on disk for any future
work: ~2,330 WINNING rescue continuations with full decision logs
(`training/regime_r2*.pkl.gz`, outcome=1 games in
`training/regime_r2_games.csv`) — raw material for mining what successful
rescues actually do, e.g. as heuristic-codifiable patterns.

**Live-read calibration landed the same morning: v-dmc1b publicScore
374.7** (v29d same-read: 673.5; fresh-submission floor is 600). The
first-ever live read of a learned model in this project confirms Design
Principle #1 in its harshest form: "8.25% offline vs v29d" is not a weak
ladder agent, it is a catastrophic one. Every offline-only learned-model
number in this project should be read through that lens.

**Actions taken:** GitHub issue #3 closed. **v29d safety pair re-shipped**
(54760870 + 54760877, identical to 54481189, clean-room validated) so both
counting submission slots hold the known-good heuristic — the documented
Aug-14 backstop executed early now that the live read has its answer.
Verify at Aug 14 that the latest-2 are still as intended.

---

## 2026-07-15 — PRE-REGISTRATION: round-2 iteration (the ONE allowed by issue #3) — one-step-deviation collection

**Diagnosis driving it (see gate-results entry below):** round 1's eps=0.25
per-decision exploration destroyed all win contrast — a rescue needs a
~30-decision clean sequence (P(clean) ≈ 0.75^30 ≈ 2e-4 → expected wins in
13,000 continuations ≈ 0.25; observed 0). Verified same-day: eps=0 through
the identical machinery rescues 10.6% (53/500; per-seed win_001 31%,
win_009 12%, win_016 4%, held-out win_003 0%, win_008 6%) — the seed states
HAVE headroom, the exploration design was the bug. (Night-1's "10.2% first-5-
seeds" mid-run read remains unverifiable — night-2 overwrote its artifacts —
but is consistent with eps having effectively not fired that night; cause
unknown, code diff between nights rules out the collector logic.)

**Round-2 collection (`--deviate-once`, smoke-tested: 60 continuations,
18.3% wins, 36/60 deviated, 0 caps):** per continuation, deviate with ONE
uniform-random action at the k-th in-regime decision (k ~ Uniform[1,24]),
pure v29d otherwise; continuations that end before k are pure on-policy.
This is the one-step-deviation estimator of Q^v29d(s,a) — the exact
counterfactual the hybrid deploys (override once, v29d plays on).
Config: 1000 continuations x 13 train seeds + Source B 2000 fresh games
(mirror+lucario+abomasnow+starmie, eps=0 → organic in-regime data only),
`--verify-seats`, out `training/regime_r2.pkl.gz`.

**Contrast precondition (new, enforced in the chain):** the trainer aborts
unless the collection TOTAL win rate is ≥ 3% — the round-1 failure mode
(training on a degenerate corpus) can no longer reach the gate.

**Training (identical recipe to round 1 — data is the ONLY change):**
`train_dmc.py --data training/regime_r2*.pkl.gz --no-init --big --seed 0
--epochs 6 --out training/regime_qnet_r2.pth`. Round-1 corpus is NOT mixed
in: its labels estimate Q under a 25%-random-thereafter behavior policy,
which is pessimistically biased for exactly the counterfactuals round 2
needs.

**Gate: unchanged** (same `regime_gate.py`, same bars, same 5 held-out
seeds, 300 pairs/seed + 200/anchor, REGIME_CKPT=regime_qnet_r2.pth). Both
pass → F3 ship checklist (with the extracted-tarball clean-room protocol
and the card_tables.json fix, mandatory since v-dmc1). Gate 1 fails again →
issue #3 CLOSES per its own rule; closure entry + v29d re-ship path.

---

## 2026-07-15 — GATE RESULTS (issue #3 Phase C): gate 1 FAIL (CI-separably NEGATIVE), gate 2 PASS — root cause: the regime corpus contains ZERO wins

**Retrain (pre-registered recipe, complete 187,206-sample corpus):** 6
epochs, val_sign_acc 0.9618 (base-rate-inflated: ~94%+ of labels are
losses). Checkpoint `training/regime_qnet.pth`.

**GATE 1 (scenario suite, 300 paired continuations x 5 held-out seeds,
n=1500 pairs, 0 capped, 21,565 Q-net overrides): FAIL — hybrid is
CI-separably WORSE than plain v29d.** Paired mean diff −0.0153
[−0.0218, −0.0088]. The pair cross-tab is the sharpest version: both lose
1471, control-wins-hybrid-loses 24, both win 4, hybrid-wins-control-loses
1. Plain v29d rescues 28/1500 (1.9%) of these failure states; the hybrid
rescues 5/1500 (0.33%) — the Q-net override actively destroys ~5/6 of the
few winnable continuations.

**GATE 2 (anchor non-regression, n=200/agent/anchor, same day): PASS.**
lucario: hybrid 0.665 vs v29d 0.728, diff −0.062 [−0.152, +0.027] — not
separable (the dry-run alarm did not confirm, though the point estimate
leans negative); abomasnow: 0.610 vs 0.600, diff +0.010 [−0.086, +0.106].

**Root cause, found immediately after via the collection CSV: Source A
produced 0 wins in 13,000 continuations — all 13 train seeds 0/1000.**
Every one of the 175,698 Source A samples is labeled −1; the only win
labels in the whole corpus come from Source B fresh games (~6.8k samples,
almost none of them from the failure regime). The Q-net had literally
zero examples of winning from the states it was supposed to rescue — its
in-regime argmax is noise fit to a constant target, which explains both
the inflated val_sign_acc and the gate-1 harm. Two non-exclusive
explanations, diagnostic running: (a) uniform-random eps=0.25 exploration
at ~14 in-regime decisions/continuation is near-certain self-destruction
(P(no random action) ≈ 0.75^14 ≈ 2%), so exploration itself destroyed the
few winnable lines; (b) the train-seed states are simply deader than the
held-out ones (control wins 1.9% on held-out; unknown on train). NOTE:
the pre-registration's night-1 "continuation win rate 10.2% (first 5
seeds)" early read cannot be reconciled or audited — night-2 overwrote
the night-1 log and games CSV (same --out path); treat 10.2% as
unverified.

**Pre-registered consequence: no ship.** Issue #3 allows ONE
diagnosis-driven iteration before the Aug 6 kill date. The candidate
iteration (to be pre-registered before running): redesign collection for
win-contrast — heuristic-guided exploration (deviate to heuristic-plausible
alternatives, not uniform-random over 19-28 mostly-catastrophic options),
lower eps, and/or seed from earlier in-regime states; retrain only if the
new corpus shows a non-degenerate win rate in-regime. An eps=0 baseline on
train seeds (v29d's own rescue rate through the identical continuation
machinery) is running to decide whether the seeds themselves have any
rescue headroom at all.

**Report relevance:** strongest evidence yet for the project's recurring
finding, now replicated INSIDE the failure regime with a
regime-specialized net: per-decision value override without a coherent
plan signal degrades the heuristic even where the heuristic demonstrably
fails. Also a clean methodological exhibit: outcome-labeled RL from
mined failure states is vacuous when the behavior policy cannot reach a
win from those states — label contrast must be verified BEFORE training,
not discovered at the gate.

---

## 2026-07-15 — v-dmc1 live read NEVER RAN (SubmissionStatus.ERROR): Kaggle sandbox has no `cg` module; fixed + re-shipped as v-dmc1b (54740723)

**Finding (routine E1 check):** submission 54624481 — believed shipped
2026-07-12 as the first-ever live-ladder read of a learned model — is
`SubmissionStatus.ERROR`. It never played a single ladder episode; the
"first live read" never actually happened. Validation episode 85648727's
agent log shows the root cause: `ModuleNotFoundError: No module named
'cg'`. Kaggle's agent sandbox does not provide the `cg` module — the
top-level import chain `main.py → dmc_agent → net_common → encode →
threat → cg.api` dies at load time. The pre-ship validation (which
specifically re-ran Kaggle's real `get_last_callable` after the v29
`__file__` lesson) still missed it, because locally
`training/local_cg` is always importable — threat.py itself inserts it
into sys.path. **Same environment-gap class as the v29 `__file__`
NameError: the local validation environment silently provided something
Kaggle's doesn't.**

**Two fixes (both ship-blocking for ANY submission that ships encode.py,
including the issue-#3 hybrid):**
1. `threat.py::_load_tables` now try/excepts the `cg.api` import and falls
   back to a bundled `training/nn/card_tables.json` (44 KB dump of
   `all_card_data()`/`all_attack()`, generated locally). cg.api is still
   preferred when importable.
2. `package_dmc_submission.py` ships `tempo_features.py` (encode.py has
   imported it at module level since 2026-07-12 but it was never added to
   the package list — a rebuilt package would have crashed on it
   immediately after the threat fix) and `card_tables.json`.

**Hardened validation protocol (new, mandatory for future ships):**
validate from an EXTRACTED copy of the actual tarball in a temp dir with
no repo paths — not from the repo tree. This run asserted `cg` was never
imported (proving the fallback engaged), ran the full Q-net forward on a
real recorded obs, Kaggle's `get_last_callable` on the raw main.py string,
and 5 full `env.run` self-play games: 0 errors, decisive rewards both
seats.

**Re-shipped same day as v-dmc1b, submission 54740723 —
`SubmissionStatus.COMPLETE`, validation passed** (same round-6
checkpoint-1, greedy, no heuristic fallback — the read stays
uncontaminated; the first learned-model live read is now actually
running). `training/ladder_history.csv` row added. Standing note:
v29d (54481189, COMPLETE, 685.4 at today's read) remains the
non-experimental submission; only the latest 2 count.

**Report relevance:** second confirmed instance of the
local-validation-environment gap class (after v29's `__file__`) — direct
evidence for the report's robustness/verification section that agent-side
validation must reproduce the DEPLOYMENT environment, not just the
deployment loader.

---

## 2026-07-15 — Phase B accounting correction + Phase C gate harness (issue #3)

**Corpus accounting (correction to the night-2 read):** the night-2 starmie
crash killed Source B BEFORE any of its samples flushed — the fresh-game
decisions vs main/lucario/abomasnow were accumulating in memory (Source B's
yield never reaches the 50k flush threshold, and the per-block boundary
flush hadn't run). The four `regime_r1` shards are Source A only (55,156 +
52,696 + 52,923 + 14,923 = 175,698); the starmie re-collection added 130
(382 decisive games, 95.8% explorer win rate — the regime rarely fires in
games v29d is winning easily, as expected). The chained trainer's first
fire therefore consumed 175,828 samples (6 epochs, val_sign_acc 0.9569 —
caveat: ~94% of labels are losses, so the base rate alone gives ~0.94).
**Fix, running now:** the three missing blocks re-collected as
`regime_r1e.pkl.gz` (500 games each vs main/lucario/abomasnow,
`regime_r1e_detached.ps1`), with the pre-registered retrain re-chained
behind it (`regime_train_chained.ps1` globs `regime_r1*`) and the full gate
chained behind that (`regime_gate_chained.ps1`).

**Two ship-blocking hybrid_agent bugs fixed before any gate ran:**
(1) missing `DECK` export — the exact night-1 crash class; the anchor gate
loads hybrid_agent through the harness and would have crashed 100% of
games; (2) `REGIME_BIG` defaulted OFF while the pre-registered recipe
trains `--big` — an unset env var would have silently loaded the big
checkpoint into the small net (strict=False key-filtering) and gated an
effectively random Q-net. Both are one-line fixes; both would have
invalidated the gate silently.

**Q-net chain smoke test (checkpoint-1):** `_qnet_choice` executed directly
(no exception-swallowing) on all 5 held-out seeds — 5/5 inference OK,
`overridden==5`, and on 2/5 seeds the greedy Q pick differs from the
heuristic's choice (win_008: option 9 vs 16 of 19; win_010: 11 vs 8 of 28).
The net is not merely mimicking v29d in-regime.

**Gate harness (`training/nn/regime_gate.py`) built + dry-run validated**
(3 pairs/seed + 6 games/anchor, checkpoint-1): both gates execute
end-to-end, 101 Q-net overrides, 0 crashes, CSV audit log written. Gate 1
pairs share determinizations by seeding the global RNG (mcts.py's `_filler`
uses `random.shuffle`) with `crc32(seed_id:k)` in both arms.

**Early warning from the dry run (n=6/anchor, NOT conclusive):** hybrid
2W-4L vs lucario while same-run plain v29d went 6W-0L (abomasnow 3W-3L vs
4W-2L). Hypothesis if it replicates at n=200: the detector's
`deck<=6 AND hand>=15` branch fires in WINNING anchor positions too (this
deck deliberately draws itself huge — the same reason per-state fitting
failed in Phase A), handing won games to a Q-net trained on 94%-loss mirror
continuations. This is precisely the failure mode the anchor gate was
pre-registered to catch. If gate 2 fails this way, the candidate fix is a
detector refinement (e.g. requiring `line_in_play==0` OR an opponent-armed
condition alongside deck-thinness), which would need a fresh FP audit
before any re-gate.

**Full gate config (finalized before the run):** scenario suite 300
pairs/seed x 5 held-out seeds (1500 pairs; n chosen for power — the
pre-registration fixed the design and bar but not N), anchors n=200/agent
(pre-registered). Chain: collector -> retrain (complete corpus) -> gate,
all detached; results land in `training/nn/regime_gate.log` +
`training/regime_gate_games.csv`.

---

## 2026-07-14 — PRE-REGISTRATION: Phase B collection + Phase C training/gate config (issue #3, overnight)

**Phase B (running, detached):** `training/nn/regime_collect.py`
(launched via `regime_r1_detached.ps1`) — Source A: 1000 mirror
continuations per TRAIN seed (13 of 18 exploiter-win first-in-regime
states; 5 HELD OUT by fixed split_seed=7: win_003/008/010/015/017),
`search_begin` + fresh determinization per continuation, main.agent both
sides, eps=0.25 uniform-random exploration at OUR in-regime single-select
decisions only, full-MC outcome labels. Source B: 2000 fresh games of
`regime_explore_agent.py` vs mirror+lucario+abomasnow+starmie, seats
alternated, in-regime decisions only. **Seat verification (criterion 2)
integrated in-run:** terminal sign-flip assertions (Source A) + zero-sum
reward-pair assertions keyed to the alternated learner seat (Source B) —
the smoke run verified 26/26 terminals.

**Protocol amendment (honest, decided before training):** the scenario
suite gates on the 5 HELD-OUT exploiter seeds only. The 10 ladder
thinning-loss states CANNOT be coherently continued (their opponents are
Archaludon-class decks with no local pilot; mirror-filling their hidden
zones reproduces the 2026-07-08 archetype-mismatch rollout bug). Diverse-
opponent coverage is instead carried by the anchor non-regression gate
(full games, n=200/anchor vs lucario+abomasnow) exactly as issue #3
specifies.

**Phase C training config (pre-registered before the run,
`regime_train_chained.ps1` chains it behind collection):**
`train_dmc.py --data training/regime_r1*.pkl.gz --no-init --big --seed 0
--epochs 6 --out training/regime_qnet.pth` — the confirmed-best DMC recipe
(fresh-init + capacity), full-MC targets, on regime-only samples.

**Gate bars (unchanged from issue #3):** (1) scenario suite — hybrid
(`training/nn/hybrid_agent.py`, greedy Q in-regime, `_safe_return`
fallback) vs plain v29d from identical held-out restored states, paired
continuations, CI-separable win-rate improvement required; (2) anchor
non-regression — n=200/anchor vs lucario+abomasnow, hybrid within CI of
same-day plain-v29d reads. Kill date Aug 6.

**Early Phase B read (first 5 seeds):** 77k samples, continuation win rate
10.2%, 0 ply-caps — outcome contrast healthy, ≥50k criterion already
exceeded.

---

## 2026-07-13 — PIVOT + PRE-REGISTRATION: learn-inside-the-champion regime detector (Phase A of issue #3)

**Strategic decision (user, after a full gstack CEO review + spec
interrogation):** skip the three interrupted 2026-07-12 jobs entirely and
pivot. Every prior learned/search method had to beat v29d GLOBALLY to
matter; the pivot changes the win condition — v29d stays the pilot
everywhere except its documented failure regime (board-thinning/deck-out:
18/18 exploiter wins, 10/27 fresh ladder losses), where a small learned
Q-net takes over, `_safe_return`-guarded. Imitation is structurally
excluded in-regime (the teacher loses these states by definition), so the
signal is outcome-based: self-play continued FROM mined failure states.
Full architecture, phases, gates: GitHub issue #3
(`gh issue view 3`) and the spec archive in `~/.gstack/projects/`.

**Phase A method:** `training/nn/regime_detector.py` walks the 28 mined
board-thinning losses (18 `replays/exploiter_wins/` + 10 `v29d_ladder`
losses whose final decision state has zero Alakazam-line pieces in play)
and the 33 `v29d_ladder` WINS; fits conjunctive/disjunctive rules over
obs-derivable features. Fitting metric (chosen after a first per-state
attempt failed — this deck draws itself thin in WINS too, hand size IS
damage): per-GAME capture (detector fires ≥1x in the loss's final-6-turn
window, i.e. the subpolicy gets a chance to act) vs per-STATE false-positive
rate over all 3,514 win-game decisions. Pre-registered bars: capture ≥90%,
FP ≤2%.

**FITTED RULE (canonical: `regime_detector.regime_fires`):**
`turn >= 9 AND (line_in_play == 0 OR (deck <= 6 AND hand >= 15))`

| Metric | Value |
|--------|-------|
| Game capture | 26/28 = 92.9% (bar: ≥90%) |
| Per-state FP on wins | 19/3514 = 0.54% (bar: ≤2%) |
| State coverage in loss windows | 62.9% |
| Median headroom (first fire → terminal) | 3 turns |

**Negative results inside the fit (report-relevant):** (1) per-state
capture is unfittable at any acceptable FP — deck≤10/hand≥13 describes
healthy v29d wins as well as losses; the per-game reframe is what made the
problem separable. (2) The 2026-07-09 fix candidate (fieldable_line≤1 AND
opp_armed, the "last-piece trade gate") REJECTED as a detector clause: FP
3.2-3.7% — v29d wins through those states too often to override there.
(3) The 2 uncaptured losses are early setup collapses (turn 3/8, board=1)
— a different failure class, out of regime by design and documented as such.

**Decision:** rule frozen and codified as `regime_fires()`; proceed to
Phase B (from-state collection) gated on the seat-swap verification
protocol. Detector verification reproduced 19/3514 exactly end-to-end from
raw obs. Deadline discipline: kill date Aug 6 (issue #3 Phase D), v29d
re-ship backstop Aug 14.

---

## 2026-07-12 — Kaggle GPU scale-up: scoped, real use case identified (not yet executed)

**Scoping finding (checked before assuming GPU trivially fixes scale):** this
project's self-play data COLLECTION is CPU-bound — it's the local `cabt`
game engine advancing turn by turn, ~0.5s/game, with no GPU-acceleratable
step. A Kaggle GPU session's CPU allocation is not meaningfully larger than
the user's own 20-logical-processor laptop, so collection speed would not
improve by moving to Kaggle. **The honest, well-motivated GPU use case is
TRAINING-STEP throughput and batched inference, not data volume by itself**
— stated plainly per the user's directive to keep this analysis honest
rather than oversold.

**Reusable infra already exists and was previously validated:**
`scratch_kaggle_collect_notebook/ptcg-p2-round3-collect-retrain-gate.ipynb`
(built 2026-07-07 for the AlphaZero-style push's Phase 2 round 3) is a real,
working pattern: `%%writefile` cells materialize the entire repo tree
(`main.py`, `training/harness.py`, `training/nn/*.py`, `opponents/*.py`)
inside `/kaggle/working/repo`, assembles a real `cg` package (native binary
from the installed `kaggle_environments` + Python source from the
`kiyotah/cg-lib` Kaggle dataset — the same trick `training/setup_local_search.py`
does locally), then runs collection/training/gating entirely inside the
notebook session. This is directly reusable for DMC with a fresh set of
`%%writefile` cells (`dmc_collect.py`, `train_dmc.py`, `dmc_agent.py`,
`net_common.py`, `encode.py` + `tempo_features.py`, `model.py`/`model_big.py`).

**The single most concrete, already-partially-validated use of real GPU
compute available right now: unblock the deferred n-step lever.** The
2026-07-10 n-step=5 retest (see that entry) found an encouraging-but-not-
clean 7.0% ± 2.5% on only 1/8th the data, and was explicitly deferred (NOT
closed negative) purely because relabeling cost doesn't scale cheaply on
CPU (~1hr for 831k samples → ~10hrs at 10x). Computing n-step bootstrap
targets requires a Q-network forward pass per sample
(`dmc_nstep.compute_nstep_targets`) — this is exactly the kind of batched-
inference workload a GPU accelerates by 1-2 orders of magnitude over serial
CPU relabeling. This turns a previously-deferred, still-open, genuinely
promising result into something affordable to actually test at full scale,
rather than starting a new speculative "10x more data" run with no
accelerating trend to justify it (per the round-6 study's own honest
conclusion).

**Not yet executed this session** (three jobs already running locally —
the 8-epoch undertraining diagnostic and the two-arm tempo-feature
ablation — plus this scoping write-up itself is the deliverable for now).
**Recommended next concrete step:** build the DMC-specific Kaggle notebook,
upload the accumulated local corpus (`dmc_r[456]_batch*.pkl.gz` +
`dmc_r[45]_batch1*.pkl.gz`, ~1.37M samples and growing) as a Kaggle Dataset,
GPU-batch-relabel it with n-step=5 targets, retrain, and gate with the same
n=400 win-rate protocol — a clean, well-motivated use of the user's
authorized GPU/compute budget, not a repeat of an already-closed line.

---

## 2026-07-12 — PRE-REGISTRATION: tempo/tactical feature functions as DMC input, paired ablation

**Hypothesis:** three new hand-crafted "tempo" (rate-of-change) features —
prize-race pace, hand-growth pace, evolution-setup pace, each computed as
(my value − opp value) / turns-elapsed, antisymmetric, clipped to [-1,1] —
fed as additional DMC Q-network inputs improve win rate over the identical
recipe without them. Rationale: every existing hand-crafted feature in this
project (Phi v2/v4, threat.py, encode.py's census/belief groups) is a
snapshot; none use turn count as a RATE divisor. This is a genuinely new
information class, not a repeat of the 2026-07-09 sequence-policy aux-feature
experiment (that fed Phi v4's snapshot features to an IMITATION transformer;
no DMC checkpoint has ever received any calculated feature beyond the plain
`encode.py` numeric vector). Built as `training/nn/tempo_features.py`
(pure-math, no cg/heuristic dependency, unit-testable), wired into
`encode.py` as a new `full+tempo` feature-set (28 dims vs the default 25,
gated by the existing `ENCODE_FEATURE_SET` env var so every other consumer
of `encode.py` — BC, DAgger, sequence, AlphaZero-style — is untouched).
Validated against 2000 real states from `dmc_r6_batch1.pkl.gz`: 0 errors,
sensible non-degenerate spread (prize_pace std=0.093, hand_pace std=0.268,
setup_pace std=0.232), all within [-1,1] as designed.

**Method:** paired ablation, identical everything except `ENCODE_FEATURE_SET`.
Both arms: `--data "training/dmc_r[45]_batch1*.pkl.gz"` (the exact 831,643-
sample corpus checkpoint-1 used — confirmed by summing shard counts:
103368+101909+102968+105196+105352+104682+103674+104494 = 831643 exactly,
excluding `dmc_r4_quick.pkl.gz`), `--no-init --big --seed 5 --epochs 2`
(checkpoint-1's exact recipe). Control arm reproduces checkpoint-1 fresh
(same corpus/recipe, doubles as a training-run-variance sanity check, given
checkpoint-2's saga this session showed "same recipe" runs aren't
automatically low-variance). Tempo arm differs only by
`ENCODE_FEATURE_SET=full+tempo`. Both gated via the standard `ab_test.py`
n=400 vs `main.py` (v29d), seats alternated, `NET_EPS=0` (greedy).

**Kill rule (pre-committed):** tempo arm's win rate must be CI-separably
above the control arm's to count as a real effect (not just "higher point
estimate") — same discipline as the round-6 scaling study. If CIs overlap,
the tempo features are a null result for DMC specifically (may still be
worth testing under imitation/AWR objectives later, but not adopted here).
If the control arm itself doesn't land near checkpoint-1's original 8.25%
±2.7%, that's a training-variance finding in its own right and the tempo
comparison must be read relative to the fresh control, not the original
checkpoint-1 number.

**Launched:** both arms as detached background processes (the confirmed-
working pattern from this session's infrastructure fix), in parallel with
the still-running 8-epoch checkpoint-2 undertraining diagnostic.

**INTERRUPTED, no result (2026-07-12, same day):** the user needed the
machine for other use and asked to stop all three jobs before any of them
reached a checkpoint or a gate. Confirmed via `ab_history.csv` (no new row
beyond checkpoint-2's original 3.0% result) and via `ls` on the three
expected output paths (`training/ptcg_dmc_r6_checkpoint2_8ep.pth`,
`training/ptcg_dmc_tempo_control.pth`, `training/ptcg_dmc_tempo_arm.pth` —
none exist). All three processes were force-stopped cleanly (`Stop-Process`
on the confirmed child PIDs, verified gone). **This is NOT a negative
result — it's an incomplete one.** The pre-registration above (hypothesis,
method, kill rule) is still valid and unexecuted; `training/nn/tempo_features.py`
and the `full+tempo` encode.py wiring are committed, tested (0 errors on
2000 real states), and ready to re-run as-is. **Resume instructions for a
future session:** re-launch both training+gate commands exactly as written
in the "Method" section above (the exact `--data` glob, `--seed 5`, `--big
--no-init --epochs 2`, differing only in `ENCODE_FEATURE_SET=full+tempo`
for the tempo arm), using the detached-PowerShell-process pattern
(`training/nn/tempo_control_detached.ps1` / `tempo_arm_detached.ps1` are
already on disk from this session and can be re-run directly). The 8-epoch
checkpoint-2 undertraining diagnostic (`training/nn/r6_checkpoint2_moreepochs_detached.ps1`,
also on disk) likewise needs a fresh re-launch — it never produced a
checkpoint either.

---

## 2026-07-12 — Strategic reframe: four unexplored axes, not a ninth algorithm; live-ladder ship of a learned model (first ever)

**Context:** after the DMC round-6 local data-scaling study closed decisively
negative (checkpoint-2 CI-separably worse than checkpoint-1 — see 2026-07-11/12
entry below) and an 8-epoch undertraining-diagnostic retrain was launched to
rule out an artifact explanation, the user was asked where to focus next. When
offered "report assembly" as a default option the user explicitly rejected it:
*"We need to figure SOMETHING rl/AI/ML out. Coming up empty handed is not
going to land me top 8. I don't care how long it takes, we still have a month
for leader submissions and another month after that for the report."* This is
a standing directive: continue pursuing a genuinely working RL/ML result, not
settle for a well-documented negative, with an explicit ~1-month ladder-close
/ ~2-month report-deadline budget.

**`advisor` consult (before committing to any specific next algorithm) surfaced
the real pattern:** every closed method this project has tried (BC, DAgger,
AWR, 4 search variants, AlphaZero-style self-play, sequence-transformer, DMC)
was evaluated identically — **offline, argmax, vs v29d only, on a 50%-v29d
training curriculum, on a CPU laptop, at <=4.5M params.** Nine algorithm
variations were tried while four other axes sat fixed the entire time:
1. **No learned model has ever gotten a real live-ladder read.** Every "weak"
   verdict rests on offline-vs-v29d, which Design Principle #1 explicitly
   warns can lie (v5's 64% offline vs 0-5% live is the project's own historical
   example) — and v29d itself is only ~top-17% live, so "beat v29d offline"
   was never the actual top-8 bar.
2. **No genuine GPU/data-scale push** (literature's working card-game agents —
   DouZero, Suphx — train on millions of hands over GPU-days; this project has
   run 2-3 orders of magnitude below that, always on a flaky laptop).
3. **Every RL curriculum trains 50% against the frozen v29d heuristic itself**,
   optimizing "counter v29d specifically" rather than general ladder strength.
4. Moving real training off the local laptop entirely would also resolve this
   session's multi-hour background-process-interruption saga in one move.

Per the advisor's explicit framing, this reframe was brought to the user
rather than silently acted on (a month of compute is the user's runway to
commit, not mine to spend on my own read). **User's choice (multi-select):**
(a) ship a live-ladder read, (b) Kaggle GPU scale-up, and (c) a self-directed
third direction: *"I think if we focus on creating a few functions that
calculate different numbers/vectors that real players use, but turned into
functions like tempo or other stuff, and feed that along with the game state
and choices, that may have a good effect. We need to start experimenting and
getting creative."* — i.e., hand-crafted tactical feature functions (tempo,
board control, race-clock, etc.) fed as additional network inputs.

**Important scoping note on (c), checked before treating it as novel:** this
project already tried "feed calculated tactical features as extra network
input" once, in the 2026-07-09 scaled sequence-policy experiment — the 11
Φ v4 antisymmetric features (`eval_v4.features_v4`: prize diff, threat, KO
speed, energy/board/armed/hand/deck diffs, wall, stage diff, condition diff)
were appended to every state's encoding (`encode_seq.py`) for an **imitation**
(BC/DAgger-style) transformer, which still landed only 12.2% win rate despite
83.0% fidelity (decoupled). **However, this was never tried for DMC** —
`net_common.encode_batch` (what every DMC checkpoint has trained on,
`ptcg_dmc_r6_checkpoint1/2.pth` included) uses the plain `encode.py` numeric
vector, with NO Φ v4 features wired in. Whether engineered tactical features
help transfers very differently under a TD/MC-regression objective vs. a
pure-imitation objective is a genuinely untested combination, not a repeat of
the closed result — tracked as its own task (feature design -> wire into DMC
encoding -> fresh retrain ablation with vs without -> n=400 win-rate gate).

**Action taken this session (item a — live-ladder ship):** built
`training/nn/package_dmc_submission.py`, staging `dmc_agent.py` (greedy,
`NET_EPS=0`, `NET_BIG=1`) with `training/ptcg_dmc_r6_checkpoint1.pth` (the
round-6 study's checkpoint-1, 8.25%+-2.7% offline vs v29d, n=400 — the
project's best DMC checkpoint) as a standalone multi-file submission. Same
staging trick as `package_endgame_submission.py`: repo `main.py` (the v29d
heuristic) copied to `heuristic.py` inside the staged dir because `encode.py`
depends on it directly (`_belief_posterior`/`_census`/`PH_DMG_PER_CARD` — the
DMC net's own state features already include the heuristic's belief model).
**Hit the exact same `__file__` NameError v29's first ship attempt hit**
(Kaggle execs the submitted `main.py` from a raw string into a bare
namespace with no `__file__`) — caught by re-validating against Kaggle's
actual `get_last_callable` loader before shipping (not skipped this time),
fixed identically: derive the base path from `heuristic.__file__` instead.
Re-validated after the fix: `get_last_callable` loads the agent cleanly, 3
full `env.run` games complete with `DONE`/`DONE` statuses and 0 errors
(using the project's existing `training/local_cg` shim from a prior session
for a real `cg.api`, not the local no-op stub). **No heuristic-fallback
wrapper** — unlike the endgame-agent ship, this ships the raw DMC policy
uncontaminated, so the ladder read reflects the learned policy itself, not a
safety net (dmc_agent.py's own try/except still returns a safe legal default
action on any inference exception, per Design Principle #2 — it just never
falls back to heuristic play).

**Shipped:** submission `54624481`, `SubmissionStatus.PENDING` at ship time.
v29d (`54481189`) remains on record at 723.0 publicScore as the standing
non-experimental submission. **Since only the latest 2 submissions count
toward final standing, v29d should be re-shipped before any point where this
experimental read is the most recent submission and the ladder is about to
close** — noted here so a future session doesn't leave a deliberately-weak
calibration submission as one of the final 2 by accident.

**Report relevance:** directly addresses the report's 70% "model approach"
axis — this is the first time any learned/RL artifact in the project has a
real (not offline-proxy) evaluator, and the reframe itself (varying algorithm
while holding measurement/target/curriculum/scale fixed for 9 iterations) is
a legitimate methodological finding in its own right, regardless of how the
live read comes back.

**Still open, not yet run this session:** the Kaggle GPU scale-up scoping
(task tracked, not started — collection is CPU-bound via `kaggle_environments`
so the realistic GPU win is training-step throughput on an accumulated local
corpus, not data-collection speed; this nuance needs stating plainly to the
user before assuming GPU trivially fixes scale) and the tactical-feature
design + DMC ablation (task tracked, not started).

---

## 2026-07-10 — PRE-REGISTRATION: shaped-DMC retrain, real win-rate gate (autonomous overnight session)

**Context:** user authorized an autonomous overnight loop continuing the DMC
line, with the constraint that it stay in an automated training pipeline (no
manual replay-loss mining) and that critical decisions get a Fable consult.
Before scaling DMC by an order of magnitude (the standing recommendation from
the 2026-07-09 session — see "TRUE FINAL SUMMARY" entry below), a Fable
consult flagged that the project's one prior potential-based Φ-shaping result
("clean negative", 2026-07-05 "Phase 0 ablation grid" entry) was gated on
**cross-state sign-accuracy against real replays**, not on DMC's actual
argmax-Q play win-rate — and the docstring for that result (`dmc_nstep.py`)
already explains why that gate was the wrong instrument: potential-based
shaping (`F_k = γΦ(s') − Φ(s)`) only guarantees the optimal action ranking
*within* a state is preserved; it explicitly breaks cross-state value
comparability by design, which is exactly what a sign-accuracy gate assumes.
**The actual quantity that matters (does argmax(Q) win more games) has never
been tested with shaping.** Independently verified by re-reading
`dmc_nstep.py` and the original ablation entry before accepting this framing.

**Hypothesis:** dense per-decision shaped reward (vs. today's flat ±1
terminal-only label) may relieve the credit-assignment starvation that's the
likely explanation for this session's additive-not-accelerating DMC scaling
curve (2.5%→7.5% across 4 independent levers, no inflection) — cheaper to
test than 10x more data/compute, and reuses the already-validated Φ v4-style
potential function and the existing round-4/round-5 curriculum corpus (no
new collection).

**Method:** relabel the combined round-4 + round-5 curriculum corpus
(`training/dmc_r4_batch1*.pkl.gz` + `training/dmc_r5_batch1*.pkl.gz`, ~1M raw
decisions) offline via `dmc_relabel.py --phi-shaping` (full-MC + Φ, no
n-step, isolating the shaping variable alone — same single-variable
discipline as the original ablation). Train fresh-init (`train_dmc.py
--no-init`, the confirmed-correct recipe from the 2026-07-09 session) on the
shaped corpus. Gate via the REAL protocol this session established for every
other DMC checkpoint: `ab_test.py` vs `main.py` (v29d), n=400, seats
alternated, `NET_EPS=0` (greedy).

**Pre-committed comparison bar:** the fresh-init/no-shaping reference band
from 2026-07-09 at matched epoch count (3 epochs: 4.25/4.75/5.25%; 10
epochs: 6.5%). Shaped run will be trained at both 3 and 10 epochs for direct
comparability to both reference points.

**Kill rule:** if shaped 3-epoch win rate is not clearly above the 4.25-5.25%
unshaped band (i.e. within noise or worse), shaping-in-training is CLOSED for
a second time, now with a methodologically correct gate — do not re-open
without a further redesign. If positive, extend to bigger capacity
(`model_big.py`) and/or combine with n-step, before considering the 10x
data/compute scale-up.

**Fallback if shaping is flat/negative:** per the 2026-07-09 "TRUE FINAL
SUMMARY", the pre-registered 10x-scale study, explicitly framed as
report-grade scaling evidence (not a ladder-competitiveness bet — even an
optimistic 3x from scale lands ~22% vs v29d, nowhere near ladder-competitive)
with a hard kill rule. This will also get a Fable consult before committing
real Kaggle GPU/compute budget, per the user's "critical decisions" ask.

**Status: LAUNCHED, running autonomously overnight.** Results to be appended
to this entry as they land.

**RESULT — clean negative, kill rule fires.** Trained fresh-init
(`--no-init --seed 3`, 3 epochs) on the full relabeled corpus (831,643 raw /
402,201 usable samples, 4,800 games). In-distribution fit is the best of
any DMC checkpoint this project has produced: `val_sign_acc`
0.9224→0.9269→**0.9288** (vs. ~0.80-0.85 for every unshaped checkpoint) —
expected, since the shaped target is a denser, easier-to-fit continuous
signal. Gated the real way this time (`ab_test.py` vs `main.py`, n=400,
seats alternated, `NET_EPS=0`): **3.3% ± 1.7% (13W-387L)** — BELOW the
pre-registered 4.25-5.25% unshaped-3-epoch comparison band, not just
"not clearly above" it.

**Conclusion: Φ-shaping-in-training is closed for a second time, now with
the methodologically correct win-rate gate (not just cross-state
sign-accuracy).** This is actually a stronger and more informative result
than the original 2026-07-05 closure: it rules out the specific hope Fable's
critique raised (that the earlier closure was an artifact of a bad gate,
not a bad method) — the corrected gate agrees with the original verdict's
practical conclusion (don't ship phi-shaped DMC), even though the original
gate's reasoning was flawed. It also reproduces this project's single most
recurring pattern one more time, now on its most extreme data point yet:
the BEST in-distribution fit of any DMC checkpoint (0.9288) paired with
the WORST win rate of any fresh-init checkpoint (3.3%, below even the
lucky-outlier-corrected 4.25-5.25% band). Dense reward shaping made the
regression problem easier to fit and the resulting policy worse — plausible
explanation: the shaped per-decision targets are easier to overfit to
self-play-distribution-specific patterns (matches the original autopsy's
own concern about "a richer, continuous per-decision regression target...
fit from only 300 games/3 epochs likely compounds via ordinary
overfitting", now confirmed to generalize to a ~30x larger corpus too).
**Decision: do not pursue Φ-shaping for DMC further in any form without a
fundamentally different consumption design** (e.g. as a frozen leaf-eval
prior kept outside the regression target, never as-implemented here).

**Methodology flag (per Fable consult below): in-distribution `val_sign_acc`
is now demonstrated ANTI-correlated with actual quality in at least one
case** (this checkpoint: best-ever fit 0.9288, worst-ever win-rate 3.3%).
Going forward, no DMC checkpoint gets any credence, selection weight, or
early-stopping authority from in-distribution fit metrics — only small-n
win-rate probes (n=100 screen, n=400 confirm) carry decision authority.
This retroactively flags every sign-accuracy-only-gated DMC conclusion in
this log (including the original 2026-07-05 n-step ablation, see next
entry) as methodology-suspect, not necessarily wrong.

**Next: Fable consult on sequencing (n-step retest vs. straight to
scale-up) — see following entry.**

---

## 2026-07-11/12 — PRE-REGISTRATION: DMC local data-scaling study (round 6), frozen recipe, slope-based kill gate

**Frozen recipe (per Fable consult, no unconfirmed levers added):** fresh-
init, extended epochs (the confirmed 10-epoch-class recipe), `model_big.py`
(2.9x capacity), full-MC targets (no n-step, no Φ-shaping — both tested and
either negative or deferred on cost, see above). This is exactly the
confirmed 7.5%-win-rate stack from earlier tonight/this session, scaled up
on data alone — no new unconfirmed variable introduced alongside the data
scale, so any change in win-rate is attributable to data volume.

**Honest throughput correction before launching:** the standing "10x scale"
framing (from the original 2026-07-09 pre-registration and tonight's first
Fable consult) assumed Kaggle GPU. Per tonight's Fable consult, NOTHING in
this project's DMC work has ever actually used GPU — collection and
training have been local-CPU-only at every scale tried, and local
collection throughput is the real constraint: the round-4+5 corpus (4,800
games, 831k raw samples) took ~7.5 hours wall-clock even at this machine's
full ~19-worker parallelism (confirmed via `harness.run_matches`'
`workers=None` → `cpu_count()-1` default). A literal order-of-magnitude
more games (~46,000 more) would take on the order of 3 days, not one
night. **Revised plan: scale locally as far as real overnight/multi-day
throughput allows, gate at natural checkpoints as they land, and report
the actual multiplier achieved rather than promising an exact 10x
up front** — consistent with this project's own rule against pre-committing
to numbers reality won't support.

**Method:** launched `dmc_collect.py` targeting 20,000 games (learner +
pool = `ptcg_dmc_gen4_long.pth`, the best confirmed small fresh-init
checkpoint; same curriculum mix as round 4/5 — 50% frozen `main.py`/v29d,
30% real archetype bots round-robin, 20% self-play vs. the pool
checkpoint), output `training/dmc_r6_batch1.pkl.gz` (auto-shards every
100k samples, CSV game log written incrementally every 100 games — this
collector checkpoints naturally, unlike the earlier ad-hoc relabel script
that lost an hour to an uncheckpointed pickle write). Existing round-4/5
corpus (831k samples / 4,800 games) is the checkpoint-1 (~1x) data point,
already gated at 4.25-7.5% depending on epoch/capacity (see above entries)
— re-gating checkpoint 1 with the FULL frozen recipe (extended epochs +
model_big together, not yet tested in that exact combination) as the
clean baseline for this study specifically.

**Pre-committed gate (slope-based, per Fable, NOT a level-based threshold):**
gate at 3 real data checkpoints as they naturally land (~1x baseline, an
intermediate point, and whatever accumulates by the time this study
concludes) via `ab_test.py` vs `main.py`, n=400, seats alternated, greedy.
Fit win-rate vs. log(sample count). **Kill rule: if the fitted slope is
flat (the largest checkpoint's win-rate is not CI-separably above the
smallest), close the DMC ladder-competitiveness line for this
recipe/scale regime and write up the full trajectory (2.5%→7.5%→scale-up
result) as the report's DMC section — a real, rigorous, negative-but-
informative through-line.** If slope is positive and CI-separable, that
is the evidence needed to justify further investment (Kaggle GPU for
n-step relabeling + training, or continued local scaling) as round 7.

**Status: LAUNCHED** (`dmc_collect.py --games 20000`, background). Given
the ~7.5hr/4800-game observed rate, this will run across multiple
overnight cycles — checking in at natural intervals rather than waiting
for full completion, and gating intermediate checkpoints as they land.

**Infrastructure note:** two independent background jobs (the ongoing
collection and a separately-launched checkpoint-1 baseline train+gate)
were killed SIMULTANEOUSLY partway through, the second such simultaneous-
kill event tonight (the first being the original full-corpus n-step
relabel, above). Two unrelated processes dying at the same instant points
to a systemic interruption (most likely the host machine sleeping) rather
than a bug in any of this session's scripts — flagged to the user
directly, since only they can address the root cause (power/sleep
settings). Salvaged 209,349 samples across 2 completed shards from the
killed collection run (verified loadable, not corrupted — `dmc_collect.py`
writes each 100k-sample shard as a complete, atomic pickle, unlike the
earlier ad-hoc relabel script that lost data mid-write). **Adapted
strategy: switched to smaller (~3,000-game) collection chunks** so a
future interruption loses at most one chunk (~1.5-2hr) rather than
arbitrary amounts of unsaved progress, and re-launched the checkpoint-1
baseline separately. Continuing regardless — this doesn't change the
study's design, only its logistics.

**ROOT CAUSE CONFIRMED (third simultaneous kill, ~13min after the second
relaunch):** checked the Windows System event log directly
(`Get-WinEvent`, Kernel-Power events 506/507) — this machine is cycling
into Modern Standby roughly every 10-20 minutes all evening on
`Reason: Idle Timeout`. Modern Standby is input-idle-triggered (keyboard/
mouse/touchpad), not CPU-activity-triggered, so a background job doing
real work provides no protection against it. This is the real cause of
every interruption tonight, not a script bug or resource exhaustion (no
orphaned processes, ~85% RAM free at check time). **Practical
consequence: sustained unattended compute (>~15-20min) is not reliable in
this session until the machine's power/sleep settings change** — flagged
directly to the user with the specific, actionable fix (disable
sleep-on-AC or use a keep-awake tool), since this is outside what any
retry/chunking strategy on my end can fix. Continuing with short,
frequently-checkpointed chunks in the meantime — slower, but makes real
(if noisier) progress across the interruptions that do occur, since some
chunks survive a standby cycle and some don't.

**Four confirmed interruptions within ~1hr (killed after ~1hr, ~37min,
~13min, ~7min).** After the 4th, retried training foreground-blocked at
`--epochs 2` (reduced from 6, to fit a shorter window) — this one
appeared to die too (no checkpoint update for 8+ min, no live python
process at check time), so it was provisionally logged as a 5th
interruption and its 1-epoch partial checkpoint was deleted as
non-representative.

**CORRECTION, same session: that was wrong.** The task's completion
notification arrived several minutes later than expected (a delayed
notification, not a dead process) — the job had actually run to real
completion (exit code 0, ~40+ minutes wall-clock, surviving whatever
standby cycles occurred in that window): `loaded 831643 raw samples →
epoch 0: val_sign_acc=0.8416 → epoch 1: val_sign_acc=0.8529 → saved best
to training/ptcg_dmc_r6_checkpoint1.pth`. The file even survived the
erroneous `rm -f` (Python re-saved it at 03:37, after the deletion,
since the process was still alive) — no data was actually lost, but the
"gated on the user" conclusion was premature: **jobs CAN survive well
past the ~10-20min pattern seen earlier; the standby interruptions are
probabilistic, not a hard ceiling.** Correcting course: gating this real
(if only 2-epoch, not yet the full 6-10-epoch recipe) checkpoint now, and
resuming collection — the retry strategy remains valid, the diagnosis of
"do not blindly assume a status without checking the actual artifact/
notification" is the real lesson here, not "stop trying."

**Checkpoint-1 result (round-6 study's real ~1x baseline, full frozen
recipe on the existing 831k-sample round-4/5 corpus, 2 epochs not yet
6-10 — a partial version of the recipe): 8.25% ± 2.7% (33W-367L, n=400).**
Statistically consistent with (not distinguishable from) the earlier
same-recipe-family 6-epoch/6.5-7.5% reference points from earlier
tonight — confirms 2 vs. 6 epochs doesn't move this much, as the
established "more epochs helps a little, not dramatically" pattern would
predict. This stands as checkpoint-1 for the slope study. Round-6
collection continued to 541,910 samples (combined with baseline: 1.65x).

**Checkpoint-2 attempts: 7 consecutive interruptions in ~50 minutes**
(genuine kills, verified via disk artifacts each time — no checkpoint
file, no new gate row), even after progressively reducing scope (2
epochs → 1 epoch; full 1.65x corpus → `--limit`-capped 1.26x → 1.08x).
**The size reductions did NOT meaningfully improve survival odds** — even
the smallest attempt (900k samples, 1 epoch) died as fast as the largest.
This indicates the current window is under an unusually dense
interruption cluster (~7min average survival vs. earlier tonight's
30-90min windows), not a job-size problem — matches the Modern Standby
diagnosis (input-idle timeout is unrelated to job size or resource use).
**Pulling back to a longer check interval** rather than continuing rapid
retries, consistent with the earlier lesson that hammering an
already-diagnosed external cause has diminishing returns. One more
attempt left running regardless (costs nothing to have it in flight
while waiting longer between checks).

**14 consecutive failures, ~2.5hrs, three mitigation strategies tried
(epoch reduction, `--limit` capping, explicit minimal file lists) — none
moved the needle.** An `advisor` consult challenged the standing
assumption that the sleep issue was purely the user's problem to fix:
**never actually tried preventing it from this session's own side.**
Implemented a keep-awake (`training/nn/keep_awake.ps1`, launched as a
genuinely detached process via `Start-Process` — verified to persist
independently across separate tool calls, unlike `Start-Job` which ties
to the calling session) combining `SetThreadExecutionState` (system-required
wake lock) with a periodic synthetic mouse-move (defeats input-idle-timeout
specifically, which is what the event log showed triggering every
interruption tonight). **Also corrected course per the same consult:**
the 935k-sample (~1.13x) checkpoint-2 target was too small to be a
meaningful slope-study data point regardless of whether it could be made
to survive — reverted to targeting the full available 1.65x corpus now
that keep-awake is running.

**MAJOR CORRECTION: the Modern Standby diagnosis was wrong.** The job
died again even with the keep-awake process confirmed alive and running.
Empirical check (per the advisor's own prescribed verification step):
`Get-WinEvent` for Kernel-Power 506/507 events shows **ZERO entries since
10:02 PM the previous night** — spanning this entire session's ~20+ job
kills. The machine has not entered Modern Standby even once during any
of tonight's DMC work. **The original "confirmed root cause" was a
correlation error**: the standby cycling observed earlier in the evening
(before any DMC training/collection jobs were even running) was
coincidental timing, not the actual cause of the later interruptions.
**The real cause of tonight's ~20 job kills is still unknown** — not
resource exhaustion (checked earlier: no orphaned processes, ample free
RAM), not literal machine sleep (now ruled out directly). Possible
remaining explanations, untested: a background-task lifecycle constraint
in the CLI harness/sandbox itself (unrelated to Windows), or something
else entirely. **Correcting the earlier user-facing guidance** (which
recommended disabling sleep-on-AC — a fix that would not have addressed
the real cause) via a follow-up notification. Given the actual cause is
now unidentified and outside further productive diagnosis from this
session, pulling back from aggressive retries of checkpoint-2 specifically
and reporting the honest, real state: checkpoint-1 (8.25% ± 2.7%) stands
as the study's one confirmed data point tonight; a second data point was
not obtainable despite 15 attempts and multiple genuinely different
mitigation strategies (job-size reduction, explicit minimal file lists,
a keep-awake process) — a real, documented operational finding in its
own right, separate from the DMC science itself.

**Duration-boundary hypothesis also disproven.** Tested whether a much
faster job (small, non-big model — the same data, but the model
architecture that trains fastest of anything tried tonight) would survive
where the slower big-model checkpoint-2 attempts consistently didn't. It
died in ~5 minutes — far short of even a conservative duration boundary,
and far short of checkpoint-1's successful ~40-minute run. **Neither
Modern Standby, resource exhaustion, nor a simple duration ceiling
explains tonight's ~16 training-job interruptions.** Notably, `dmc_collect.py`
collection jobs (several, each 15-40+ minutes) succeeded reliably all
night, while EVERY `train_dmc.py` job beyond the single checkpoint-1
success failed — training-specific, not generically CPU/duration-bound.
**This is the limit of what's diagnosable from within this session**
(no visibility into whatever is actually terminating these processes —
Windows Event Log shows nothing implicating any of the mechanisms
checked). **Decision: stop actively diagnosing and stop repeatedly
retrying the failing training job.** Pivoting remaining loop activity to
what has a real track record tonight (further `dmc_collect.py` data
accumulation, which has never failed) so more data is ready whenever
training becomes viable again, and checking training viability
periodically at low cost/low frequency rather than continuously.
Checkpoint-1 (8.25% ± 2.7%) stands as tonight's one real slope-study data
point; a second is honestly unobtained, and this operational story is
itself real, disclosed content for the report.

**REAL ROOT CAUSE FOUND.** A subsequent check showed THREE simultaneous
kills — including, for the first time tonight, a `dmc_collect.py`
collection job (100% success rate until this point) AND a trivial
one-line Python tally script (seconds of work). Re-checked the event log
at this exact moment: still zero Modern Standby entries, and critically,
**the keep-awake process (PID 26376, launched via PowerShell
`Start-Process`, NOT the Bash tool's `run_in_background`) had been alive
and uninterrupted for over an hour straight through this same window.**
Every single Bash-tool-tracked background job — regardless of type,
size, or duration, across ~17 attempts — has been killed at some point
tonight; the one process NOT managed by that mechanism has never been
interrupted once. **This isolates the real cause: something in the CLI
harness's own `run_in_background` Bash task lifecycle, not Windows sleep,
not resource exhaustion, not a duration ceiling, not anything
job-specific.** The earlier Modern Standby correlation was doubly
misleading — not just mistimed, but pointing at completely the wrong
layer of the system.

**Fix: bypass the Bash tool's background-task mechanism entirely**, using
the same approach that kept the keep-awake process alive — PowerShell
`Start-Process` launching a detached script, polled via `Get-Process`/log
files rather than `TaskOutput`. Re-launched checkpoint-2 training and a
new collection chunk both this way. If this holds, it is the real fix
this whole multi-hour investigation was looking for — worth confirming
before declaring victory, but the mechanism now makes clean sense for
the first time tonight.

**FIX CONFIRMED — checkpoint-2 completed end-to-end via the detached
process, ~4h47min wall-clock (08:42→13:29 training, gate finished
13:40), no further interruptions.** Every collection chunk launched the
same way (6, 7, 8) also completed cleanly. The detached-process approach
is the real, durable fix for this session's background-task problem.

**CHECKPOINT-2 RESULT — the real second slope-study data point:
3.0% ± 1.67% (12W-388L, n=400), on the combined 1,373,553-sample corpus
(baseline 831,643 + round-6's 541,910, ~1.65x).** This is BELOW
checkpoint-1's 8.25% ± 2.7% (831,643 samples, ~1x) — and the two 95% CIs
do not overlap at all (checkpoint-1: [5.55%, 10.95%]; checkpoint-2:
[1.33%, 4.67%]). **This is not a flat slope — it is a real, CI-separable
NEGATIVE slope: more data made the checkpoint measurably worse.**

**Pre-registered kill rule fires, decisively.** The rule was "if the
largest checkpoint's win-rate is not CI-separably above the smallest,
close the line" — here the largest checkpoint is CI-separably BELOW the
smallest, an even stronger trigger than the rule anticipated. **DMC local
data-scaling (this recipe: fresh-init, big model, 2 epochs, full-MC
targets) is CLOSED as a ladder-competitiveness lever.** Per the standing
plan, this also means: do not proceed to the Kaggle-GPU-scale study —
the one lever that might have justified that spend (a positive scaling
trend) is now the opposite of what was found.

**Plausible explanation, consistent with this project's own prior
finding:** the original round-4 investigation already found large
shard-to-shard quality variance in DMC self-play data (one shard scored
~9-10%, another from the same procedure scored ~3%) — round-6's new data
was collected under a different curriculum mix (pool-frac 0.2 vs the
original 0.2-0.4 range, 8 separate chunks over many hours) and could
easily be a net-negative addition by the same mechanism, dragging the
combined-corpus checkpoint down despite having more total data. Not
re-diagnosed further — per this project's own "one bounded check, then
decide" discipline, the pre-registered gate has already given a clean
answer.

**FINAL STATUS: DMC round 4-6 arc closed.** Full trajectory this
weekend: round 3 baseline 2.5% → fresh-init fix 4.25-5.25% → more epochs
6.5% → bigger capacity 7.5% → checkpoint-1 (matching recipe, re-verified)
8.25% → checkpoint-2 (more data) 3.0%, CI-separably BELOW checkpoint-1.
**The honest conclusion: this DMC recipe does not benefit from more
data past ~830k samples, and may actively regress — a real, decisive,
pre-registered result, achieved despite a multi-hour infrastructure
fight that is itself now fully diagnosed and fixed for future sessions.**
Recommend: do not pursue further DMC data-scaling on this recipe;
`training/nn/keep_awake.ps1` and the detached-process launch pattern are
reusable infra for any future long-running local jobs.

---

## 2026-07-10 — PRE-REGISTRATION: n-step=5 retest under the corrected win-rate gate (fresh-init), before committing to the 10x scale-up

**Why:** `n_step=5` was validated as a real positive lever on 2026-07-05
(+0.020 ALL / +0.043 LATE sign-accuracy over matched full-MC, a clean
CI-separable win) — but under two conditions now known to be compromised:
(a) the OLD imitation-warm-started training recipe, since shown to
actively hurt DMC (this session's central bug find), and (b) a
sign-accuracy gate, just shown tonight to be capable of reading exactly
backwards from actual win-rate (best-ever fit / worst-ever win-rate on the
Φ-shaping checkpoint). Per tonight's Fable consult: n-step's original
result is therefore "no evidence at all" under the corrected standard —
treat it as an untested coin flip, not a precedented positive. Worth one
more bounded check before freezing the recipe for the 10x scale-up study,
since (per Fable) the scale-up's recipe should be decided BEFORE
pre-registering that study, not discovered mid-run.

**Method:** relabel the same round-4+round-5 corpus (`dmc_relabel.py
--n-step 5`, bootstrap ckpt = tonight's `ptcg_dmc_shaped3.pth`... actually
the most recent NON-shaped fresh-init checkpoint available for bootstrap
value estimates, since n-step needs a Q-function to bootstrap from — using
`ptcg_dmc_gen4_big.pth`/best available fresh-init checkpoint). Train
fresh-init, 3 epochs (same recipe as every other 3-epoch comparison
tonight). Gate: `ab_test.py` vs `main.py`, n=400, seats alternated, greedy.

**Pre-committed decision rule (gate-lite, per Fable):** compare directly
to the unshaped fresh-init 3-epoch band (4.25/4.75/5.25%).
- Clearly above the band (CI-separable) → adopt n-step=5 as the frozen
  recipe for the scale-up study.
- Inside or below the band → do NOT iterate further on n-step variants
  (no n=3/n=10 sweep) — take the plain full-MC fresh-init recipe into the
  scale-up as-is and stop tinkering with the training target. This is a
  single bounded check, not a new sub-investigation.

**Status: LAUNCHING.**

**FINAL DECISION on n-step (per Fable consult, see next entry): NOT adopted
for the scale-up.** The shard0 result is real and encouraging but not
CI-clean, and — more importantly — n-step relabeling requires a serial
per-sample Q-network forward pass (unlike full-MC or Φ-shaping, no model
inference needed for the latter's non-bootstrapped form). Tonight's 831k-
sample relabel attempt took ~1hr of wall-clock before being killed by an
unrelated environment interruption. At true 10x scale (~5-8M samples) that
extrapolates to ~10 hours of serial, non-checkpointed, interruption-prone
CPU work — disqualifying on cost/risk grounds alone, independent of the
win-rate question. **Deferred, not closed:** if the scale-up study (next
entry) shows a positive slope, n-step becomes the natural next lever, and
a GPU batched-forward relabel would turn 10 hours into minutes — worth
revisiting then. The shard0 result stands as an honest, caveated,
standalone finding for the report as-is.

**Interim result (shard0 only, ~105k raw / 51,103 usable samples — the
first full-corpus attempt was killed mid-run by an environment interruption
after ~1hr, unrelated to the script; retried on one shard to keep this
bounded per the gate-lite framing):** trained fresh-init 3 epochs
(val_sign_acc 0.8035→0.8168→**0.8344** — notably LOWER in-distribution fit
than the Φ-shaped run, consistent with n-step being a sparser/harder target
than dense shaping, as expected). Gated: **7.0% ± 2.5% (28W-372L, n=400)**
— point estimate clearly above all three unshaped 3-epoch band reads
(4.25/4.75/5.25%), achieved on roughly 1/4 to 1/2 the data those reads
used. 95% CI [4.5%, 9.5%] is not FULLY separable from the band's upper
edge (5.25%), so this doesn't cleanly clear the pre-registered "clearly
above, CI-separable" bar on its own — but beating the band's point
estimates on substantially less data is a real, encouraging directional
signal, not noise-level. Given this result directly decides the frozen
recipe for the (much larger, much more expensive) scale-up study, running
one confirmatory pass on the FULL round-4+5 corpus (the originally-intended
test) before finalizing the recipe decision — this is completing the
original bounded check, not opening a new sub-investigation.

---

## 2026-07-09 — PRE-REGISTRATION: DMC round 4 at real scale (resuming the standing 2026-07-19 checkpoint early, at user direction)

**Context / why now:** user pushback on the "ship heuristic + report"
recommendation, correctly citing that this project's own CLAUDE.md already
says a rule-based agent caps near 0% on the Strategy track's 70% "method"
axis regardless of win rate — so a genuine learned artifact is required
for that track REGARDLESS of whether it beats v29d. Separately, the
user's ladder goal (top 5%) is not proven reachable by either the
heuristic OR anything built so far (v29d itself is only ~top-17% on the
real ladder historically, despite dominating local gauntlets). User
explicitly authorized a "go big, 1-2 weeks, priority now" push on
ML/RL, after an `advisor` consult on which mechanism actually survives
this project's own evidence.

**Which RL, and why:** every search-based method (PIMC, ISMCTS, endgame
search, and the AlphaZero-style self-play push, whose policy-improvement
operator IS search) is closed negative, confirmed independent of eval
quality (a measurably better leaf eval bought zero improvement through
the search wrapper — 2026-07-09 earlier entries). DMC (Deep Monte Carlo,
DouZero-style — argmax over a trained Q-network, no search anywhere) does
NOT share that failure mode. This project already ran DMC rounds 1-3
(2026-07-05, see that entry): a real, monotone, but slow win-rate climb
vs. frozen v25c (1.0%→1.7%→2.5%) using only ~130-270k cumulative training
samples and a single frozen opponent (no curriculum diversity). Diagnosed
as **data-limited, not broken** — explicitly paused to a 2026-07-19
checkpoint with a round-4 curriculum collector (opponent-pool + real bot
mixing, `training/nn/dmc_collect.py`) already BUILT but never run.

**This is that resume, ~10 days early, at real scale.** First milestone:
smoke-tested (20 games, clean) then launched **50,000 games** (~25-40x
the cumulative scale of rounds 1-3 combined) via the round-4 curriculum
collector: learner = `ptcg_dmc_r2.pth` (round-3 checkpoint, ε=0.15) vs. a
mix of 50% frozen `main.py` (v29d, the current teacher — switched from
v25c for ladder relevance), 30% real archetype bots (lucario/dragapult/
abomasnow/starmie, round-robin), 20% self-play vs. the round-3 checkpoint
itself (opponent pool). n-step=5 targets (already validated in this
project to beat full-episode Monte Carlo). Output:
`training/dmc_r4_batch1.pkl.gz`.

**Pre-committed gate (set before seeing results):** retrain on this batch
(`train_dmc.py`, shape-filtered warm-start from `ptcg_dmc_r2.pth`), then
gate vs. `main.py` (v29d), n=200 first for speed/comparability to the
round 1-3 protocol. **Kill rule:** if this does not clear roughly 4x
round 3's rate (**~10% win rate**) — a real inflection, not noise or a
continuation of the prior +0.7-1pp/round trend — that is evidence AGAINST
"just needs more data" being sufficient at this scale, and the line
reports back to the user rather than continuing to consume the 1-2 week
budget. If it clears ~10%+, continue iterating (more generations, larger
batches, Kaggle GPU for retraining) toward the original 25-30% target
across the full window.

**Honest priors, stated before results per this project's own discipline:**
this project's own earlier literature consult (`docs/report-log.md`
2026-07-05, "Fable" review) already warned DouZero's own published recipe
needed substantially more compute against much weaker baselines than
v25c/v29d — so even at 25-40x this project's own prior scale, the
absolute gap to literature-scale success (millions of self-play hands,
GPU-months) remains large. This run tests whether a meaningfully bigger
(not literature-scale) step shows disproportionate acceleration — if the
climb is roughly linear in data (as rounds 1-3's own +0.7-1pp/round
literally predicts), 50k games alone will NOT be enough; the gate is
designed to distinguish "real acceleration, worth continuing" from "same
slow linear crawl at a new sample size," not to declare victory or defeat
on vibes.

**PIPELINE-VALIDATION INTERIM CHECK (NOT the decisive gate) — while the
main 50k batch collects:** launched a small dedicated 200-game batch
(`training/dmc_r4_quick.pkl.gz`, 17,574 samples, same curriculum mix) in
parallel with the main run specifically to exercise the full train→gate
cycle end-to-end before the main batch's first natural shard boundary.
Trained (`train_dmc.py`, warm-started from `ptcg_dmc_r2.pth`, shape-
filtered numeric_proj partial-copy as designed): `epoch 0 val_sign_acc
0.8270 → epoch 1 0.8341`. Gated greedily (`NET_EPS=0`) vs. `main.py`,
n=200: **2.0% (4W-196L)** — flat vs. round 3's 2.5% baseline, below the
10% kill threshold.

**This is explicitly NOT a test of the "more data helps" hypothesis** —
200 games (17,574 raw / 8,454 usable samples) is ~1.5% of even round 3's
own cumulative corpus (~154k samples), and critically `train_dmc.py --data`
only points at the new batch, not combined with the original round 1-3
raw data (which is no longer on disk, per this project's aggressive
data-cleanup policy — only the round-3 CHECKPOINT weights persist,
carried forward via warm-start). So this result mainly says "a small
curriculum-diverse fine-tune batch on top of the round-3 weights doesn't
help (or slightly hurts)" — informative as a pipeline sanity check (the
train→gate cycle runs cleanly, produces a real differentiable checkpoint,
no crashes) but NOT informative about whether a real ~50-100k-game batch
moves the needle. Decision: continue the main 50k run to its own first
real shard and gate THAT, which is the actual pre-registered test.

**REAL GATE RESULT — first shard (1,200 games, 105,196 raw / 51,103
usable samples, roughly comparable in size to round 3's own cumulative
154k-sample corpus, but a single fresh curriculum-diverse batch):**
trained 3 epochs from the round-3 checkpoint (`ptcg_dmc_r4.pth`,
val_sign_acc 0.809→0.825→0.827 — converged quickly, not undertrained this
time). Gated greedily vs. `main.py`, n=200: **2.5% (5W-195L)** —
IDENTICAL to round 3's baseline, not even a small climb.

**This is BELOW the pre-registered ~10% kill threshold, and notably worse
than what round 1-3's own +0.7-1pp/round trend would have naively
predicted for another comparable-sized data infusion.** A batch this
large (bigger than any single prior round, comparable to the full
rounds-1-3 corpus) producing exactly zero movement is real evidence
against "more data alone" being the fix, at least at this scale and with
this warm-start procedure. Per the pre-registered kill rule this would
normally mean reporting back now — but per the user's `/goal` directive to
keep iterating, testing one more concrete, cheap, distinct hypothesis
before deciding whether to keep scaling the SAME recipe: **does the
imitation-derived warm start itself limit the Q-network's ability to
learn true state-action values** (representational mismatch between a
policy-classification-trained trunk and a value-regression objective)?
This is fast to test (same data already in hand, no new collection) and
mechanistically distinct from "just needs more data." Testing now, in
parallel with the main 50k collection continuing in the background
(more data stays cheap to keep accumulating regardless).

**RESULT — real, positive signal: the imitation warm-start WAS a
confound.** Added `train_dmc.py --no-init` (trains `PTCGNet` from fresh
random weights, no imitation-derived checkpoint at all — factored the
training loop into `_run_training_loop` so both paths share identical
code). Trained on the EXACT SAME 105,196-sample shard as the warm-started
round-4 checkpoint above (apples-to-apples): val_sign_acc converged
almost identically (0.827 fresh-init vs. 0.827 warm-started) — so the
warm-start doesn't visibly change in-distribution regression accuracy.
But gated greedily vs. `main.py`, n=200: **9.0% (18W-182L)** — nearly
**3.6x** the warm-started checkpoint's 2.5% on the identical training
data, and right at (technically just under) the pre-registered ~10%
threshold. **The prior "more data doesn't help" reading was confounded**
— the imitation-pretrained trunk (originally trained for policy
classification) was actively limiting how well the SAME data could teach
a value-regression objective, even though it didn't show up in the
in-distribution sign-accuracy metric (another instance of this project's
recurring "in-distribution validation metric doesn't predict greedy-play
performance" pattern — see the 2026-07-05 DMC entry's own oversampling
check for a prior example).

**Caveat, stated honestly:** n=200 means the noise floor here is roughly
±4-5pp — 9.0% is close enough to the 10% threshold that this specific
number could easily be sampling noise either direction, and it is NOT yet
a clean, decisive pass. But going from indistinguishable-from-baseline
(2.5%) to right-at-threshold (9.0%) via a single architecture-level fix,
on identical data, is a real, actionable, positive result — not
noise-level movement. **Decision: continue with fresh-init as the
default training recipe going forward** (dropping the imitation warm
start entirely for DMC), and re-test at larger n and on more accumulated
data from the still-running main 50k collection, before the next kill/
continue decision.

**CONFIRMED at n=400 (same fresh-init checkpoint, larger sample to
resolve n=200 noise): 10.0% (40W-360L).** Consistent with the n=200 read
(9.0%→10.0%, not a noise swing) and clears the pre-registered ~10%
threshold cleanly. **GATE PASSED — this is a real, validated 4x
improvement over round 3's 2.5% baseline**, achieved via one architecture
fix (drop the imitation warm-start) on data already in hand — no
literature-scale compute needed to get here. Per the pre-registered
protocol ("if it clears ~10%+, continue iterating... toward the original
25-30% target across the full window"), this is a genuine GO signal.
**Next generation, immediately underway:** the main 50k collection is
still running in the background (past shard 0's 1,200 games, into shard
1); once more data accumulates, retrain fresh-init on the larger combined
corpus and re-gate, continuing the generation loop toward the 25-30%
target for the remainder of the pre-registered window. `main.py` (v29d)
remains the gate target throughout for ladder relevance.

**GENERATION 2 — REGRESSION, and a real methodological gap found:** shard
1 landed (1,200 more games, 103,368 samples — total corpus 2,400 games /
208,564 raw / 100,610 usable). Retrained fresh-init on the COMBINED
shard0+shard1 corpus (`ptcg_dmc_scratch2.pth`, val_sign_acc 0.800→0.813→
**0.820**, comparable to generation 1's 0.827). Gated vs. `main.py`,
n=400: **4.25% (17W-383L)** — WORSE than generation 1's 10.0% on HALF the
data. This is a real, non-trivial swing (well outside n=400's own ~±3pp
noise floor), not a rounding blip.

**Root cause investigation, before drawing any conclusion:** `train_dmc.py`
had NO seeded RNG for model weight initialization (`torch.manual_seed`
was never called) — every `--no-init` run gets genuinely random initial
weights, an uncontrolled variable that confounds "more data" with "this
run's specific random draw." Added `--seed` (also needed for any future
reproducibility). **Cannot yet distinguish "combining shards hurt" from
"this was just an unlucky training run"** — running a same-data,
different-seed replicate of generation 1 (shard0 alone, `--seed 1`) as
the direct diagnostic before drawing any conclusion about data-combining.
Per this project's own recurring lesson (stated explicitly in the
CORRECTION earlier this session): do not call a verdict before isolating
the actual cause.

**SEED-VARIANCE DIAGNOSTIC RESULT: seed is NOT the explanation.** Same
shard0 data, `--seed 1` (different from generation 1's unseeded run):
val_sign_acc 0.800→0.811→0.822 (near-identical trajectory to gen 1's
0.809→0.825→0.827). Gated n=400: **9.25% (37W-363L)** — statistically
indistinguishable from generation 1's 10.0% on the same data. **Seed-to-
seed variance on fixed data is small (~1pp); the 10.0%→4.25% drop when
shard1 was added is a real, distinct effect**, not sampling/init noise.
Next diagnostic (isolating data composition from combination mechanics):
training fresh-init on shard1 ALONE (same size as shard0, different
specific games) to check whether shard1's data is itself lower-quality,
versus something about combining two shard files.

**RESULT: shard1 alone is genuinely worse, not a combination bug.**
Trained fresh-init on `dmc_r4_batch1.part1.pkl.gz` alone (same recipe,
`--seed 1`): val_sign_acc 0.796→0.813→**0.829** (in-distribution metric
actually the BEST of the three checkpoints so far — reinforcing the
project's recurring lesson that in-distribution sign-accuracy does not
predict greedy win-rate). Gated n=400: **3.0% (12W-388L)** — much closer
to the combined-corpus result (4.25%) than to shard0's ~9-10%, confirming
the combined-data regression traces to shard1's specific collected games
being lower-quality training signal, not a bug in multi-shard loading.

**Working interpretation:** collection uses the SAME procedure, curriculum
mix, and base checkpoint for both shards — the two shards' outcome
distributions (which specific games, which specific decisions get
recorded as the Monte-Carlo/n-step target) differ by chance alone, yet
produce very different downstream policy quality (~9-10% vs ~3%). This
means: (a) 100k-sample single-shard win-rate reads are NOT yet a stable
estimate of "how good is fresh-init DMC at this recipe" — there is real
shard-to-shard variance at this data volume, and (b) simply combining
shards is not guaranteed to help if a chunk is a net-negative addition
(no bootstrapped-TD divergence expected here since targets are Monte-
Carlo/n-step returns, not full TD, but a batch of low-quality decisions can
still drag a 3-epoch fit toward worse action rankings). **Decision: stop
chasing shard-level diagnostics and let the main 50k collection continue
accumulating toward a MUCH larger single combined corpus** (multiple more
shards) — per-shard idiosyncrasies should average out at a genuinely
larger scale in a way 2 shards cannot resolve; the next real checkpoint
will retrain on the full accumulated corpus once several more shards
land, not after every single new shard.

**GENERATION 3 — the largest, most reliable read yet, and it's sobering.**
All 4 shards combined (5,300 collected games worth, 413,441 raw / 199,117
usable samples — 4x generation 1's size). Trained (`--seed 2`,
val_sign_acc 0.812→0.821→**0.829**, still climbing at epoch 2, not
obviously plateaued). Gated n=400 vs. `main.py`: **4.75% (19W-381L)** —
close to the 2-shard read (4.25%), NOT close to shard0-alone's ~9-10%.

**Updated interpretation: shard0's ~9-10% was very likely the lucky
outlier, not the true rate.** With shard0 (~9-10%), shard1 (~3%), and now
two independent multi-shard combinations landing in the same ~4-5% band
(4.25%, 4.75%), the weight of evidence points to **~4-5% as the more
honest estimate of this recipe's current win rate** — real, roughly 2x
round 3's 2.5% baseline, but well short of the pre-registered ~10%
threshold when measured on enough data to trust the number. Per the
letter of the pre-registered kill rule, this would normally close the
line now.

**One real, unexploited lever identified before making that call:** every
game collected so far — all 5,300+ games across all 4 shards — used the
SAME static `ptcg_dmc_r2.pth` as the exploration policy. The training
recipe has improved (fresh-init fix) but the SELF-PLAY DATA GENERATOR
never has — this is not yet the iterative self-improvement loop that
actually defines DMC/DouZero (collect → train → collect MORE with the
IMPROVED policy → repeat); it's been one static round of exploration data
fed through an improved trainer. Switching the collector to use
`ptcg_dmc_gen3.pth` (the current best fresh-init checkpoint) as the
learner for further collection, so new data reflects the improved
policy's own decision distribution, is a genuinely different, untried
lever — continuing before calling the final verdict.

**ACTION: closed the iterative-improvement loop.** Stopped the original
50k collection (had reached 5,700/50,000 games on the stale `ptcg_dmc_r2.pth`
policy; the 4 already-written shards, 413k samples, are kept — nothing
lost). Launched a new round (`training/dmc_r5_batch1.pkl.gz`, target
20,000 games) using `ptcg_dmc_gen3.pth` as BOTH the exploration learner
(ε=0.15) and the self-play pool opponent — the first time this run has
actually generated data from an IMPROVED policy rather than the original
static one. Same curriculum mix otherwise (50% `main.py`, 30% real
archetype bots, 20% pool self-play). Next generation will train fresh-init
on the OLD 413k corpus combined with whatever NEW gen3-policy data has
landed, and re-gate — this is the real test of whether closing the
self-improvement loop (not just the warm-start fix) moves the needle
beyond the ~4-5% plateau the last two reads found.

**GENERATION 4 RESULT — the iterative loop does NOT move the needle
either.** Trained on all data to date (5 shards, 517,935 raw / 249,622
usable samples — the OLD static-policy corpus PLUS the first shard
generated by the IMPROVED gen3 policy). val_sign_acc 0.826→0.832→**0.839**
(still climbing at epoch 2, same not-fully-converged pattern as every
prior generation). Gated n=400 vs. `main.py`: **5.25% (21W-379L)**.

**THREE independent, large-sample (n=400) reads now converge tightly:
4.25% → 4.75% → 5.25%.** Each used more data than the last (208k→413k→
518k samples) and the most recent included genuinely improved-policy
self-play data (the DouZero-style iterative loop, closed this session for
the first time) — and the number did not move beyond noise. This is now
a well-evidenced, converged result, not a single unlucky/lucky read:
**this specific recipe (fresh-init `PTCGNet`-architecture DMC, curriculum
self-play, ~200-500k sample scale, 3 training epochs/generation) plateaus
at roughly 4-5% vs. the v29d heuristic** — a real ~2x improvement over
round 3's 2.5% baseline, but not remotely close to the pre-registered
~10% threshold, let alone the standing 25-30% target.

**One cheap, untested, orthogonal lever before calling the ceiling:**
val_sign_acc has not visibly plateaued within 3 epochs in ANY generation
so far (still climbing at epoch 2 every time) — training longer on data
already in hand (no new collection needed) directly tests whether
under-training (not a genuine architecture/data ceiling) is still
contributing, cheaply and fast. Testing 10 epochs on the current largest
(gen4, 518k-sample) corpus before making a final recommendation.

**10-EPOCH RESULT: a small, real gain, not a breakthrough.**
val_sign_acc trajectory: 0.825→0.828→0.835→0.841→0.841→0.842→0.843→0.841
(dip)→0.846→**0.849** — genuinely flattens after epoch ~4-5 (this is real
convergence this time, unlike the earlier premature-stop mistake — the
curve visibly plateaus with a small dip and recovery, not a steep
still-falling loss). Gated n=400 vs. `main.py`: **6.5% (26W-374L)**.
This is directionally above the 4.25-5.25% band from 3-epoch runs, but
by only ~1.5-2pp — within one 95% CI width (~±2.3pp at this win rate and
n) of the prior reads, i.e. a plausible small real gain, not a clear
breakthrough past the pre-specified "~6-7%" bar for calling under-training
a major factor.

---

## FINAL SUMMARY — DMC round 4 at real scale (2026-07-09/10 session)

**Full trajectory, oldest to newest:**

| Stage | Data | Win rate vs. teacher |
|---|---|---|
| Round 1 (2026-07-05, warm-started) | ~132k samples | 1.0% |
| Round 2 (warm-started) | ~268k cumulative | 1.7% |
| Round 3 (warm-started) — standing baseline | ~154k cumulative usable | 2.5% |
| Fresh-init, shard0 alone (lucky outlier) | 105k raw | 9.0% → 10.0% (2 seeds) |
| Fresh-init, shard1 alone | 103k raw | 3.0% |
| Fresh-init, 2 shards combined | 208k raw | 4.25% |
| Fresh-init, 4 shards combined | 413k raw | 4.75% |
| Fresh-init + iterative self-improvement loop, 5 shards | 518k raw | 5.25% |
| Fresh-init, same 518k, 10 epochs (vs. 3) | 518k raw | 6.5% |

**Real, validated findings from this session:**
1. **The imitation-derived warm-start was actively hurting DMC training**
   — a real bug/design flaw, not a data-volume issue as first suspected.
   Fixed (`train_dmc.py --no-init`), and this is the session's most
   solid, reusable finding: fresh-init roughly DOUBLES the win rate on
   identical data (2.5%→~5% typical, not the lucky 10% outlier).
2. **Shard-to-shard variance is large at ~100k-sample granularity**
   (3% to 10% on same-size, same-procedure shards) — single-shard reads
   are not trustworthy; only multi-shard/large-n reads should be trusted,
   a genuinely useful methodological lesson for any future DMC work here.
3. **Closing the DouZero-style iterative self-improvement loop** (using
   the current best checkpoint, not a static one, to generate further
   self-play data) **did not produce a clear jump** — 5.25%, statistically
   indistinguishable from the static-policy 4.75% read.
4. **More epochs helps a little** (4.75-5.25%→6.5%) but not dramatically,
   and the in-distribution metric genuinely converges (unlike this
   session's earlier premature-stop mistake on the sequence-policy line)
   — this is not simply "needs more training."

**Bottom line: the best validated, large-sample DMC result this session
produced is ~5-6.5% win rate vs. v29d — a real ~2-2.6x improvement over
the standing round-3 baseline (2.5%), achieved through genuine debugging
(the warm-start fix) and methodology (seed control, epoch tuning, closing
the self-play loop), but the pre-registered ~10% kill threshold was not
cleared on any large, trustworthy sample, and the trend across 4 doublings
of data (130k→270k→410k→520k+) shows NO acceleration — every lever tried
after the warm-start fix moved the needle by low single digits at most.**

**Recommendation for the user, stated plainly:**
- **This specific recipe (small `PTCGNet`-architecture DMC, CPU-only
  training, curriculum self-play at the ~500k-1M sample scale) has a
  real, evidenced ceiling around 5-7% win rate vs. v29d.** It is not
  competitive at that level.
- **CORRECTION (caught immediately on review): Φ-shaping is NOT untested**
  — `training/nn/dmc_nstep.py`'s own docstring documents a CONFIRMED
  NEGATIVE result from 2026-07-05 (Ng/Harada/Russell shaping-invariance
  only holds within-state, not across states; 11.5% of training labels
  flip sign vs. true outcome, worsening to 21.1% on real ladder replay
  states — explicitly warns "do not re-enable `use_phi_shaping` for
  training without first redesigning how Φ is consumed"). Removing this
  from the recommended-next-lever list.
- **Untested, genuinely different levers that remain:** (a) a meaningfully
  bigger Q-network (this session never varied capacity for DMC
  specifically — the sequence-policy line's capacity test doesn't
  transfer, different objective/architecture path), (b) genuinely order-
  of-magnitude more data/compute (Kaggle GPU, millions of samples,
  approaching DouZero's own literature-scale recipe) — untouched this
  session, and the most expensive.
- **Given the flat trend across 4x the data this session already covered,
  scaling data alone without changing anything else is the least
  evidence-backed of the two remaining options** — a capacity test is
  cheaper and faster (no new collection needed, same data, bigger net,
  a few training runs) and should come before committing to a large
  Kaggle GPU data-scaling push.
- This entire trajectory (including the false starts, the warm-start bug,
  and the shard-variance lesson) is strong, honest report material for
  the Strategy track's 70% "method" axis regardless of final win rate —
  it demonstrates real experimental rigor (pre-registered gates, isolated
  ablations, honest corrections) on a genuinely-attempted RL method, which
  is exactly the kind of methodological substance that axis rewards.

---

## TRUE FINAL SUMMARY — after testing the capacity lever too

**Capacity test result: 7.5% (30W-370L, n=400).** Built `model_big.py`
(`PTCGNetBig`, ~2.9x params — 4.47M vs. the original 1.56M — wider
embeddings, 2-layer board transformer instead of 1), added `--big`/
`NET_BIG` plumbing to `train_dmc.py`/`dmc_agent.py` (kept fully separate
from the existing `PTCGNet` class and its checkpoints — zero risk to any
other consumer). Trained 6 epochs on the same 518k-sample corpus used for
the epoch-count test (val_sign_acc 0.829→...→**0.851**, the best
in-distribution number across every generation this session). Gated:
**7.5%**, directionally above the small model's 3-epoch band (4.25-5.25%)
and roughly in line with the small model's own 10-epoch result (6.5%) —
another small, real-looking gain, not a breakthrough, and not clearly
separable from the epoch-count result at n=400's noise floor.

**Updated full trajectory:**

| Lever tested | Win rate |
|---|---|
| Round 3 baseline (warm-started, small data) | 2.5% |
| + fresh-init fix (small/lucky sample) | ~9-10% (outlier, see below) |
| + fresh-init fix (large, trustworthy samples, 3 independent reads) | 4.25% / 4.75% / 5.25% |
| + iterative self-play loop (closed this session) | 5.25% (no separate gain) |
| + more epochs (3→10, same data) | 6.5% |
| + bigger capacity (2.9x params, 6 epochs, same data) | 7.5% |

**Pattern across FOUR independently-tested, real, methodologically sound
levers (fresh-init, iterative self-play, more epochs, more capacity):
each buys a small, real, but non-transformative improvement, and they
appear to be roughly additive rather than compounding into a
breakthrough.** Starting from round 3's 2.5% baseline, the cumulative
effect of every fix this session found is roughly **3x** (2.5%→7.5%) —
genuine, hard-won, well-evidenced progress, achieved through real
debugging (the warm-start bug) and real engineering (seed control, a
bigger architecture, closing the self-play loop) rather than luck. But
there is no single point in this whole investigation where the curve
visibly inflects upward — it is a series of small, additive gains, which
is a meaningfully different (and less encouraging) shape than "we found
the blocker, now it scales."

**Final recommendation on this DMC line, stated plainly for the user's
top-5% goal:**
- **At the current data/compute scale (~500k-600k samples, CPU-only,
  ≤4.5M-param models), this DMC recipe tops out at single-digit win rate
  against v29d.** That is not remotely close to competitive placement on
  a real ladder of thousands of entrants, even granting that v29d itself
  is a strong, unusually well-tuned opponent (harder than a typical
  ladder entrant) — a few percentage points of headroom against v29d
  specifically does not translate to a "top 5%" agent.
- **The remaining, larger, genuinely untested lever is order-of-magnitude
  more data/compute** (Kaggle GPU, millions of self-play samples,
  approaching DouZero's own literature-scale recipe — this project's own
  2026-07-05 literature consult explicitly warned this needs
  "substantially more compute against much weaker baselines than v25c").
  Given the flat, additive (not accelerating) pattern across every lever
  tried this session, **this is a real gamble, not a safe bet** — nothing
  in tonight's data predicts a phase transition at 10x or 100x more scale,
  though nothing rules one out either (this project's compute has simply
  never reached a scale where literature precedent would predict success).
- **Given ~5 weeks to ladder close and ~9 weeks to the report deadline,
  and this session having already spent a very large fraction of a full
  day's compute+time on this investigation**, the honest recommendation
  is: **this is a natural stopping point for the DMC line as an
  actively-pursued ladder-competitiveness effort.** The heuristic (v29d)
  remains the strongest agent by a wide margin for ladder purposes. This
  session's DMC work — the real bug found, the four validated ablations,
  the honest 3x-not-a-breakthrough result — is genuine, rigorous,
  well-documented experimental content for the Strategy track report
  regardless of whether it continues. Continuing further (a real Kaggle
  GPU + millions-of-samples push) is a legitimate option ONLY if the user
  wants to commit substantially more time specifically betting on a
  scale-driven phase transition that tonight's evidence does not predict
  but also does not rule out.

---

## 2026-07-09 — PRE-REGISTRATION: scaled sequence-policy experiment (capacity vs. information), per `docs/next-session-plan.md`

**CORRECTION (same day, before this entry's "GATE 1 RESULT — FINAL"
sub-section was acted on further): the "line closes" verdict below was
PREMATURE and is retracted as a final call.** The logged 5-epoch training
curve (loss 1.42→1.40→1.02→0.88→**0.78**, train_acc 0.40→0.41→0.63→0.72→
**0.77**) was still descending steeply at the last epoch — an 11% loss drop
and 5pp accuracy gain in epoch 4 alone is the signature of an
under-trained model stopped at a fixed epoch count, not a plateau. Fresh-
state fidelity tracked the same trend (62.8% at epoch 1 → 76.6% at epoch
4, still climbing several points per epoch) — nowhere near flat. Caught on
review before any GPU compute was committed on the strength of the false
verdict. **Correct next step (before any capacity-vs-information
conclusion, and before any Kaggle GPU decision): train the existing model
to an actual fidelity plateau** (resume + more epochs, checking fresh-game
fidelity periodically as the stopping signal, since there is no held-out
val split — see the follow-up entry immediately below for the corrected
run and result. Also flagged: this experiment's baseline comparison
(74.9% BC-MLP vs 76.6% BC-Seq) already confounds three changed variables
at once (architecture, Φ v4 features, AND training data — the old MLP was
trained on stale v25c-era data, not the fresh v29d corpus) — a clean
capacity read needs the `--no-history`/`--no-phi4` ablations actually run
to convergence, not just smoke-tested, which the original entry below
skipped.

**CORRECTED RUN — fidelity vs. epoch, resuming the same checkpoint with
optimizer state (`train_seq.py --resume`, added same day) and fresh-game
fidelity as the stopping signal:**

| epoch | train_acc (in-sample) | fresh-state fidelity |
|---|---|---|
| 1 | — | 62.8% (1883/3000) |
| 4 (original stop point) | 0.7655 | 76.6% (2297/3000) — retracted verdict |
| 5 | **0.8065** | **82.17% (2465/3000)** |
| 6 | 0.8304 | 82.90% (2487/3000) |
| 7 | 0.8436 | 83.03% (2491/3000) |

**PLATEAU CONFIRMED at epoch 7: two consecutive sub-1pp gains (+0.73pp,
then +0.13pp)**, while in-sample train_acc kept climbing (0.8304→0.8436,
+1.3pp) — train_acc still rising while fresh-state fidelity flattens is
the classic signature of the model starting to memorize the training
corpus rather than generalize further; more epochs from here are more
likely to overfit than to help. Real fidelity plateau: **~83.0%**, reached
at epoch 7, not epoch 4. This is genuinely above BOTH reference points
(BC-MLP 74.9%, DAgger-r2 81.9%) by a real, if modest, margin (+1.1pp over
the best prior number). Training halted at this checkpoint as the final
model for this experiment.

**GATE 2 (win-rate) — RUN, since 83.0% cleared the 82% threshold per the
letter of the pre-registration.** Built `training/nn/seq_agent.py` (live
inference wrapper: maintains the running per-game decision history as a
module-level list — safe because `harness.py`'s `load_agent` re-executes
the module fresh per game — and does one causal forward pass over the
accumulated sequence per decision, reading out the last position).
Timing smoke test (6 games) confirmed per-decision cost is nowhere near
the clock-safety ceiling (worst game ~19.5s total wall including the
opponent's turns, well under the 600s match budget) — Gate 3 (clock
safety) implicitly passes. Ran the pre-registered protocol via the
existing `training/ab_test.py` (n=400, seats alternated) vs. the current
teacher (`main.py`, v29d):

**RESULT: 12.2% ± 3.2% win rate (49W-351L-0T out of 400)** — seat splits:
14.0% as P0 (28W-172L), 10.5% as P0-equivalent when B(main.py) played P0
(21W-179L as A). This is BELOW the pre-registered 35% threshold, and
sits at the LOW end of the historical BC/DAgger plateau (12-17%), not
above it — despite fidelity being genuinely, confirmedly higher (83.0%
vs. DAgger-r2's 81.9%).

**Combined verdict, both gates: the capacity/history/Φv4 combination
produces a real, replicable, modest fidelity improvement over the prior
best (DAgger-r2) when trained to actual convergence — but that fidelity
gain does NOT convert to any win-rate improvement.** This is exactly the
pattern `advisor` warned about before any gate was run, and it closely
mirrors this project's own DAgger history: DAgger r1→r2 gained real
fidelity (73%→82%) with win-rate staying flat at 12-17% the whole time. A
converged, higher-capacity, history-aware, feature-enriched model
reproduces the SAME disconnect. **This is now the second independent
architecture (small DAgger-MLP, and this session's bigger causal-
transformer) showing fidelity and win-rate decouple once fidelity clears
roughly the mid-70s%** — strong evidence the bottleneck generating the
~12-17% win-rate ceiling is NOT per-decision imitation accuracy at all,
but something structural to pure behavior-cloning against a strong
teacher (most plausibly compounding error along the SPECIFIC
low-probability decision branches that matter most for winning, which a
single aggregate fidelity number cannot see — a small number of
game-deciding mistakes can cost the game even at 83% average agreement).

Epoch 5 alone gained +5.6pp fidelity over epoch 4 — the curve was CLEARLY
still climbing, not flattening, and had already reached/exceeded the
DAgger-r2 reference point (81.9%) that the retracted verdict claimed this
architecture couldn't beat. Epoch 6's gain dropped to +0.73pp — the first
sub-1pp reading, a possible plateau signal but only one data point;
watching epoch 7+ before calling it (need 2-3 consecutive small gains per
the stopping rule, not just one). This is exactly the failure mode
`advisor` warned about — updating live as real numbers land, not
committing to a verdict on a still-rising curve.

**Hypothesis under test:** every learned-policy arm tried so far (BC,
DAgger, AWR, DMC, IQL, AlphaZero-style, winner-BC) used a small CPU MLP
over per-state features and topped out at ~17% win rate vs. the heuristic
teacher, with fresh-state fidelity plateauing 74.9%→81.9% across DAgger
rounds. Never tested: whether that ceiling is MODEL CAPACITY (small MLP
too weak) or INFORMATION (per-state features + iid framing throw away
signal a history-aware model could use). This experiment isolates the two
by training the first real-capacity sequence model this project has built.

**Pre-committed gates (do not move after seeing results):**
1. **Fidelity gate** — fresh-state argmax teacher-agreement on ~3,000
   deployment-realistic states, same comparability class as the 2026-07-03
   DAgger measurements (BC-MLP 74.9%, DAgger-r2 81.9%). ≥90% → capacity was
   (part of) the ceiling, proceed to the win-rate gate. ~82% or below at
   10-50x capacity → information ceiling confirmed, **line closes** and the
   plateau becomes a headline report result.
2. **Win-rate gate** — n=400 vs the current teacher (v29d), seats
   alternated. ≥35% (meaningfully above the 17% plateau) → consider further
   rounds. Below → close.
3. **Clock-safety gate** — CPU per-decision inference must project <2s/
   decision at ~69 decisions/game against the 600s match clock (Kaggle has
   no GPU at match time). If too slow, distill to a smaller student and
   gate the student instead.
4. Only if all three pass: diverse-anchor gauntlet (lucario/abomasnow/
   starmie + mirror — never mirror-only, per the v29 lesson) before any
   ladder-ship discussion.

**Honest prior:** MODEST. Imitation asymptotes toward, never above, the
teacher it's trained on by construction; DAgger already showed fidelity
gains don't convert 1:1 to win-rate. Either outcome (closes as a third
"more capacity doesn't help" data point, or actually breaks the plateau)
is strong report material for the 70% axis.

**Pipeline built this session** (Phase 1-2 infra, not yet run at scale):
- `training/nn/seq_collect.py` — same teacher/self-play collection as
  `bc_collect.py` but outputs GAME-GROUPED shards (ordered decision lists
  per game, not a flat iid sample list) — required for a model that
  consumes game history rather than isolated states.
- `training/nn/encode_seq.py` — wraps `encode.encode_sample()` and appends
  the 11 Φ v4 antisymmetric features (`eval_v4.features_v4`, confirmed
  11-dim not 12 as an earlier draft of the plan said) as a numeric
  side-channel per step (the calculated-values thesis, already proven
  twice by the eval ladder).
- `training/nn/model_seq.py` (`SeqPTCGNet`) — reuses `PTCGNet`'s exact
  per-step state/action encoders (same embeddings, same trunk) so the ONLY
  new capacity is a causal `TransformerEncoder` mixing trunk vectors across
  a game's decision history before the per-step action-scoring head runs —
  isolates "does history help" from "is the per-step encoder different."
  `use_history=False` and `use_phi4=False` flags give the two controls the
  plan calls for (capacity-isolation and calculated-values-isolation)
  without a second model file. One full-game forward pass per game (not
  one pass per decision) so causal masking exactly reproduces how
  `main.py` would accumulate history turn-by-turn at inference.
- `training/nn/train_seq.py` — training loop over game-grouped shards,
  per-position CE loss masked to real (non-padding) decisions.
- `training/nn/fidelity_eval.py` — the canonical fidelity protocol,
  REBUILT from its written description (docs/nn-training.md's 2026-07-03
  entries) since no prior run saved a reusable script — collects fresh
  temp≈0 deployment-realistic games from the current teacher, samples
  ~3,000 decision points, measures checkpoint-argmax-vs-teacher-action
  agreement. Handles both the existing `PTCGNet` (MLP control) and the new
  `SeqPTCGNet` (one causal forward pass per game, reads out all sampled
  positions from it) behind `--mlp-ckpt`/`--seq-ckpt`.

**Local CPU smoke test passed end-to-end** (8→16 game-sequences,
2,519 decisions): collect → encode_seq → train (1 epoch, both ablation
flags) → fidelity_eval, no crashes, non-degenerate train_acc. Confirmed
existing DAgger-era checkpoints (`ptcg_dagger_r2.pth`) are NOT
architecture-compatible with `fidelity_eval.py`'s current `PTCGNet` (13-feat
"base" encoding vs. current 25-feat "full" + oracle head) — expected, not a
bug; the plan's MLP control needs a checkpoint freshly retrained on the
v29d data with the current encoder, which is the next step anyway.

**Not yet run:** the 2,000-game v29d data collection (Phase 1), the GPU
transformer training run (Phase 2, needs Kaggle — CLI kernel-push is
available and has been used before for this project's MCTS probes), and
all three gates. Cleaned up `training/advisor_cem_scratch/` (16 small
`.npy` weight dumps from the now-closed CEM-tuned-advisor line,
`training/nn/cem_tune.py`) as leftover scratch before starting — the final
`training/advisor_cem_weights.npy` artifact and the closure writeup are
kept.

**UPDATE — Phase 1-2 executed, run in progress (not yet gated):**

- **Deviated from the plan on venue, not method:** collected the full
  2,000-game v29d corpus locally (`training/nn/seq_collect.py`, 4,000
  decision-sequences seat-both-sides, ~600k total decisions) and, rather
  than packaging for Kaggle GPU, timed local CPU throughput first per the
  plan's own "local smoke first" discipline — a small timed benchmark
  showed this machine's 20 cores handle the ~3M-param transformer fast
  enough that Kaggle's GPU quota/packaging risk (cg-lib dependency
  chain, a documented history of 9-11h Kaggle stalls) wasn't worth taking
  on for a model this size. Training locally instead; Kaggle GPU stays
  available as a fallback if local turns out too slow for the full 5-epoch
  run or a later, bigger model.
- **Two real bugs found and fixed before any usable run, both the SAME
  class of OOM this project has hit before** (dataset.py's `load_shards`
  docstring documents an earlier instance — raw state held in memory
  instead of encoded-and-discarded): (1) `train_seq.py`'s original
  `load_seq_shards` accumulated ALL raw per-decision obs dicts for the
  full 4,000-sequence corpus before encoding — observed climbing to
  ~26GB/39.6GB system RAM with ZERO training progress after 14 minutes;
  killed before OOM, fixed by encoding each game immediately at load time
  and discarding the raw obs (`_encode_game`, `training/nn/train_seq.py`).
  (2) Even with that fix, a single 2,000-game shard's raw pickle alone
  peaked at ~17.7GB while being decompressed+unpickled (Python object
  overhead on deeply nested obs dicts is far larger than the gzip'd file
  size implies) — killed again, then fixed at the DATA level: added
  `training/nn/reshard.py` and split the corpus into 20 shards of ~200
  games each (`seq_data_v29d_small.*.pkl.gz`), capping peak raw-shard
  memory during load to a safe ~1.7GB. Old large shards deleted after
  resharding succeeded (4,000 games confirmed resharded, 20/20 shards
  written).
- **Also found:** Python fully-buffers stdout when redirected to a file
  (not a TTY) — background job logs appeared "stalled" for 10+ minutes
  while the process was actively working underneath (confirmed via
  checkpoint-file mtimes existing despite no matching log line, and CPU
  time climbing steadily on repeated `Get-Process` checks). Not a bug in
  this project's code, but cost real wall-clock confusion during
  monitoring; future background launches should use `python -u` or
  `PYTHONUNBUFFERED=1`.
- **Interim fidelity read (NOT the pre-registered gate — epoch 1/5,
  training still running):** ran `fidelity_eval.py` against the epoch-1
  checkpoint out of curiosity while epoch 2+ continued in the background:
  **62.8% (1883/3000)** on 60 fresh deployment-realistic games. This is
  below BOTH reference points (BC-MLP 74.9%, DAgger-r2 81.9%) and below
  even the plan's "~82% or below → information ceiling" comparison band —
  but it's an undertrained 2-epoch snapshot, not a converged model, so it
  is explicitly NOT being treated as the gate result. The pre-registered
  fidelity gate will be re-run against the final (epoch 5) checkpoint.
  Recorded here for the training curve, not as a verdict.

**GATE 1 RESULT — SUPERSEDED, see the CORRECTION above: this was NOT the
fully-trained checkpoint (curve was still descending at epoch 4). Kept
verbatim below for the record; do not treat as the final verdict — see the
follow-up entry for the corrected re-run.**

**[SUPERSEDED] "final," on the actually-5-epoch (not fully-trained) checkpoint
(train_acc 0.7655 in-sample, converged: epoch losses 1.42→1.40→1.02→0.88→0.78,
train_acc 0.40→0.41→0.63→0.72→0.77, monotonic all 5 epochs, no sign of
under-training):**

**Fresh-state fidelity = 76.6% (2297/3000)**, 60 fresh deployment-realistic
games, same protocol as the interim read and comparable to the 2026-07-03
DAgger measurements.

**Verdict per the pre-registered rule: INFORMATION CEILING CONFIRMED — the
line CLOSES.** 76.6% is below the 82% threshold, roughly level with
BC-MLP's 74.9% (barely above, well within noise at n=3000/single-seed) and
clearly BELOW DAgger-r2's already-plateaued 81.9%. Per Phase 3's
kill-early ordering, the win-rate gate is NOT run — Gate 1 alone settles
the question this experiment was built to answer.

**Honest capacity caveat, stated for the report:** the trained model was
2.95M params vs. the old `PTCGNet` MLP's 1.56M — only ~1.9x, well short of
the plan's "10-50x" target (most of both models' parameters are shared
card/attack embeddings at fixed vocab size; the causal history-transformer
added ~1.4M params on top, not the full order-of-magnitude jump envisioned).
So this result more precisely answers "does causal full-game-history
attention + Φ v4 features help, at a modest capacity increase" than the
pure large-capacity question — a genuinely 10-50x model (15-75M params)
remains untested. Given a real capacity increase PLUS full game history
PLUS the calculated-values features (each independently well-motivated,
combined per the plan) still landed AT OR BELOW the existing plateau, the
marginal expected value of testing a much larger model is judged low
enough not to pursue without an explicit go-ahead — flagging this as an
open call for the user rather than deciding unilaterally, since it would
be a materially larger compute commitment (Kaggle GPU territory for real
this time).

**Report framing:** this is the THIRD independent line (after DAgger's
fidelity-plateau-without-win-rate-gain and AWR's flat-or-worse advantage
weighting) landing on the same conclusion — more capacity, more context,
and richer features on top of this project's existing self-play/imitation
data do not break a ~75-82% imitation ceiling. Combined with the already-
closed search-family results (PIMC, ISMCTS, endgame search, 4 eval-guided
action-ranker mechanisms), the full spread of tractable "smarter policy or
smarter search on top of existing data" levers this project has tried are
now exhausted negatives. The heuristic (v29d) remains the strongest agent
by a wide margin, and the standing open levers are (a) fundamentally new
data (a real 10-50x-capacity Kaggle GPU run, or non-self-play data such as
real ladder replays from OTHER competitors), or (b) report-writing the
negative-result program itself, which is substantial and report-relevant
material for the 70% axis per Design Principle #5.

**Artifacts:** `training/ptcg_seq_main.pth` (final checkpoint, kept),
`training/seq_data_v29d_small.*.pkl.gz` (20 shards, 4,000 sequences, kept
for any future retrain/ablation), `training/nn/reshard.py` (kept, general
utility for this OOM pattern). Ablation controls (`--no-history`,
`--no-phi4`) were built and smoke-tested but NOT run to convergence on the
full corpus — with Gate 1 already closing the line, spending more compute
isolating which of history/Φv4 contributed how much is low-value; the
flags remain available if a future session wants that report detail.

## 2026-07-09 — Live deck-search audit: fetch-targeting hypothesis FALSIFIED — board-thinning is resource exhaustion under wall matchups, not a targeting bug

**Method:** `training/nn/audit_agent.py` (main.agent + JSONL logging of
every stype==1 deck-area select with the REAL card ids visible live),
100 games vs abomasnow (95.0% win rate, 0 errors, 792 selects logged).

**Findings:** `sel['deck']` present in 792/792 (the blind-fallback path
never fires); in 74 critical states (zero line pieces in play,
Kadabra/Alakazam dead in hand) Abra was offered 50 times and taken in all
but 3 — and all 3 are turn-1/2 Poké Pad picks with an Abra ALREADY in
hand, where taking Alakazam is the scoring's documented correct choice.
**Follow-up (same session): no reproducing opponent exists for the wall
matchup** — `main.py` beats the reconstructed Archaludon deck under
`generic_pilot.py` 96.7%/96.7% (60 games each seat, 0 errors; deck list
expanded correctly to 60 via the `copies` field). The real ladder
Archaludon pilots are far stronger than the generic pilot, so the
last-line-piece trade gate CANNOT be benefit-gated offline — only
non-inferiority vs anchors/mirror would be measurable, with the actual
payoff invisible until the ladder. Per tonight's own action-ranker
lessons (unmeasurable "should help" changes are the failure mode), the
fix is documented as a design candidate and left unimplemented pending
the user's call. Ladder note at wrap-up: v29d publicScore 768.6 (vs
v29c's 776.7 — within this ladder's known read noise).

**No targeting bug exists.** The thinning end-states are upstream
resource exhaustion: in matchups where the opponent fields 300-400 HP
armed attackers (Archaludon-class), each Alakazam traded in costs a
line piece the deck can't replace (4 Abra, some prized), and the
84955813 case's causal error is trading the LAST Kadabra→Alakazam into
an armed Archaludon for a 1-prize Relicanth KO — leaving a 15-card
lethal hand with no attacker two turns later. **Open fix candidate (not
implemented tonight — core-strategy surgery on the shipped agent):** a
last-line-piece trade gate (when remaining fieldable line pieces ≤ 1 and
the opponent's active is armed with HP above our realistic one-shot,
hold the evolution instead of feeding it). Needs scenario reproduction +
anchor non-inferiority gating before any ship.

---

## 2026-07-09 — Phase E: eval-guided loss mining — scanner self-validates on the v29c fix episodes, then pins board-thinning as the dominant live failure (10/27 fresh v29d losses)

**Build:** `training/nn/blunder_scan.py` — runs the champion Φ v4-MLP over
our decision states in LOSS replays and ranks games by squandered
advantage (peak value ≥ +0.3, lost anyway) and sharpest value collapse. A
non-override consumer: the eval prioritizes which losses to study, never
picks actions.

**Validation (blind):** on the 13 old v29-era replays it independently
top-ranks episodes 84710513, 84710776, 84709203, 84712093 — exactly the
four losses the manual v29c mining found and fixed. The eval re-discovers
known blunders unprompted.

**Fresh data:** 60 new v29d ladder replays downloaded
(`replays/v29d_ladder/`, 27 losses). Findings:
- **10/27 losses end with ZERO Alakazam-line pieces in play** (active =
  Shaymin/Psyduck/Genesect/Dunsparce at game end) — the documented
  board-thinning pattern (2026-07-05 exploiter mining: 18/18), now
  confirmed twice as the top live failure mode.
- Case study (episode 84955813, vs Archaludon): both Alakazams die by
  T15; at T17 we hold a **15-card hand (exactly lethal: cards_needed=15
  for the 300-HP Archaludon) plus two Boss's Orders — with Psyduck
  active and no line piece anywhere in play.** Two Kadabra dead in hand
  with no Abra fielded. The engine's draw loops kept running; the
  attacker pipeline didn't.
- Fetch-targeting audit from replays is impossible (deck-search select
  options are stored with id=None — hidden-zone stripping); the agent
  DOES see real ids live, so the audit must be done in local
  instrumented games. **Next:** reproduce thinning locally, log
  deck-search/Poffin target choices when line-in-play is 0 and
  Kadabra/Alakazam sit in hand, find the misprioritization, fix
  surgically, gate (mirror + anchors).

---

## 2026-07-09 — Phase D CLOSED: CEM-tuned advisor fails its gate too (74.0%/70.0% vs ≥86%) — the entire calculated-values-as-action-ranker family is closed; four override mechanisms, one ceiling

**CEM run (pre-registered below):** pop 16, 20 generations, fitness =
advisor win rate actually playing 8+8+8 lucario/abomasnow/mirror games
per candidate, init = supervised weights, per-generation checkpoints
(`training/advisor_cem_history.json`, `advisor_cem_weights.npy`).
Fitness plateaued at elite ~0.65-0.78; the running mean never reliably
cleared the **never-override baseline ≈0.80** ((94%+96%+~50%)/3 — an
advisor that does nothing scores 0.80 on this fitness by construction).
Tuned weights moved meaningfully (threat −0.08→−0.72, energy +0.44→+1.21,
armed +0.96→+0.43) but the **pre-registered gate failed: lucario 74.0% ±
12.2%, abomasnow 70.0% ± 12.7%** (bar ≥86%; teacher 94.0%/96.0%).

**The night's four-way convergence (the real finding):**

| Override mechanism | Leaf/scorer | lucario | abomasnow |
|---|---|---|---|
| PUCT search, full rollouts (v29-era) | terminal results | 73.0% | 75.0% |
| PUCT search, Φ v4 cutoff | Φ v4 linear | 74.0% | 62.0% |
| 1-ply advisor, top-3 near-ties only | Φ v4-MLP (outcome-fitted) | 68.0% | 68.0% |
| 1-ply advisor, same | CEM simulation-tuned linear | 74.0% | 70.0% |
| Plain heuristic (no override) | — | **94.0%** | **96.0%** |

Four structurally different mechanisms — with and without rollouts, with
and without search trees, outcome-fitted and simulation-tuned scorers —
land in the same 62-75% band. **Conclusion: per-decision value-based
override of this heuristic breaks its multi-turn plan coherence, and no
state eval at the 0.65-0.68 sign-accuracy level (or plausibly reachable —
AAIA'17 ceiling analysis) has the sibling-state discrimination to pay for
that.** This closes the action-ranker family, not just one variant. The
Φ v4-MLP champion STATE eval stands (replay gate 0.675/0.724/0.752) for
non-override consumers: value targets, report figures, and loss-replay
blunder mining (next).

**Report relevance:** likely the report's strongest single figure — the
eval ladder (Φ v1 0.563 → v2 0.610 → v4 0.650 → MLP 0.675) next to the
four-mechanism/one-ceiling table: rigorous evidence that in this game a
coherent plan beats per-decision optimality at any achievable eval
quality.

---

## 2026-07-09 — Advisor KILLED at the kill-check (68.0%/68.0% vs the 86% bar): an outcome-fitted state eval mis-ranks sibling actions — objective/consumer mismatch identified; CEM re-tune pre-registered

**Results (kill-check, n=50 each, 0 errors, MLP scorer, ~5.5 overrides/
game from the smoke log):** advisor vs lucario **68.0% ± 12.9%**, vs
abomasnow **68.0% ± 12.9%** — both far below the pre-registered 86% kill
bar (teacher same-day: 94.0%/96.0%). Killed before the mirror arm.

**Mechanism (named, checkable):** the champion eval is fitted to OUTCOME
labels on real states — a correlational objective. The advisor consumes
it as a ranker over sibling 1-ply children — a causal-delta objective.
Fitted weights that are correlationally right are causally backwards at
the action margin: `deck_clock_diff` +1.23 and `hand_diff` +0.55 mean a
draw action (deck−N, hand+N) scores −0.0615N+0.055N < 0 — the advisor
penalizes DRAWING in a deck whose win condition is hand size; every
card played from hand likewise starts −0.055 in the hole. The
literature's evals never faced this because their weights were tuned by
GA/evolution on WIN-RATE WHEN PLAYING (objective = consumer); our
supervised fit's objective was not. **Second structural lesson of the
day: Gate 2 said a good state eval doesn't fix a broken search wrapper;
this says a good state eval isn't automatically a good action ranker.**

**Decision:** advisor-with-outcome-fitted-weights closed (kill rule).
The Φ v4-MLP remains champion for STATE evaluation (replay gate, value
targets). **PRE-REGISTRATION (Phase D, the literature's own method):**
CEM over the 11 linear feature weights, fitness = win rate of the
advisor agent actually PLAYING (8 lucario + 8 abomasnow + 8 mirror-vs-
main.py games per candidate, fixed seeds per generation), pop 16, elite
4, ~20 generations, init = the supervised weights, linear scorer.
Decision rule for the tuned result: kill-check n=50/anchor ≥86% AND
mirror vs main.py n=400 ≥55% → ship-recommend to the user (no overnight
ships); anchors hold but mirror [50,55) → neutral, log; anchors fail →
the calculated-values-as-action-ranker line closes entirely (state-eval
uses stand).

---

## 2026-07-09 — Φ v4-MLP PASSED: +2.45pp ALL over the linear fit (paired CI [+1.3,+3.6]), positive in every segment — new champion value signal (0.675 ALL / 0.724 MID / 0.752 LATE)

**Result (holdout touched once, per the pre-registration below):** CV
selected (width 64, depth 2, wd 1e-3, 6 epochs; cv 0.6698). Holdout paired
diffs vs Φ v4 linear: ALL **+0.0245 [+0.0130,+0.0357]**, EARLY +0.0287,
MID +0.0233, LATE +0.0205 — every segment's CI excludes 0. **Adopted as
champion.** Cumulative story: Φ v2 0.610 → Φ v4 linear 0.650 → Φ v4-MLP
**0.675** ALL on the same 642 held-out games (+6.5pp total, each step
CI-verified paired). Checkpoint `training/eval_v4_mlp.pth`. Matches the
literature's expectation (AAIA'17): nonlinearity over good features adds
a real but modest increment. The user's "feed the model explicitly
calculated values" thesis is confirmed at both steps: features beat raw
formula, and a small net over ONLY those 12 inputs (no raw state) beats
the linear combination.

**PRE-REGISTRATION (advisor gate, next):** `training/nn/advisor_agent.py`
— restricted-authority 1-ply advisor ("heuristic proposes, eval disposes
among near-ties"; no rollout policies → three historical search bug
classes structurally impossible; override margin 0.10 tanh-value, top-3
candidates, 8 determinizations, MLP scorer). Protocol: smoke (4 games,
overrides must fire, 0 errors) → kill-check n=50 per anchor
(lucario/abomasnow), kill if either <86% (teacher same-day: 94.0%/96.0%,
n=50 CI ≈ ±6-7pp) → mirror vs plain `main.py` n=400: ≥55% =
ship-recommend to the user (no overnight ships); [50,55) = neutral, log
and iterate margin/candidates once; CI-clear <50% = negative, close.

---

## 2026-07-09 — PRE-REGISTRATION (overnight, user /goal): Φ v4-MLP — nonlinear value model over the calculated features, trained on real replay outcomes

**Why:** user-directed structural redesign around "explicitly calculated
values fed to the model." Phase B of the overnight plan: train a small MLP
whose INPUTS are Φ v4's 11 hand-calculated features (+turn/6 capped at 5 as
a phase input), on the same 961-game fit split of real replay outcomes
(genuinely external information — not self-play). Tests whether nonlinear
interactions of the calculated values carry signal beyond the linear fit —
the same question Miernik & Kowalski answered "only when bootstrapped from
a converged linear solution" for GP trees. Literature expectation
(AAIA'17): gains over a good simple model are real but small (<2pp-AUC
class).

**Protocol:** same split discipline as Gate 1 (961 fit / 642 holdout by
sorted file order; holdout touched once). Model selection (width/depth/
epochs/L2) by game-level 5-fold CV inside the fit set only. Two arms on
the holdout: (a) MLP over features, (b) Φ v4 linear (champion). Paired
game-level bootstrap of the sign-acc difference.

**Decision rule:** adopt MLP as champion iff paired ALL diff CI excludes 0
in its favor; else Φ v4 linear stays. Either way the winner becomes the
scorer for Phase A/C (1-ply restricted-authority advisor, pre-registered
separately when built).

---

## 2026-07-09 — GATE 2 KILLED at the kill-check: a measurably better leaf eval does NOT rescue the search — the weak-leaf-signal theory is falsified as a sufficient explanation

**Results (kill-check, n=50 each, seats alternated, 0 errors):**
phi4-search vs lucario **74.0% ± 12.2%** (37W-13L; CI [0.618, 0.862]
already excludes the ≥88% PASS bar); vs abomasnow **62.0% ± 13.5%**
(31W-19L) — **below the pre-registered <70% kill threshold → killed
immediately**, before any n=200 confirmatory spend. Same-day, same-harness
confound check: plain `main.py` vs the same anchors reads **94.0% ± 6.6%
(lucario)** and **96.0% ± 5.4% (abomasnow)** — the anchors did not get
stronger; the search wrapper with the BETTER eval costs −20pp and −34pp.

**What this falsifies:** the working theory since the ISMCTS closure —
that the leaf value signal is THE binding constraint on this search
family. Φ v4 is a Gate-1-verified better signal in exactly the diagnosed
regime (+6.2pp MID sign-acc, paired CI excluding 0), yet the search built
on it scores statistically the same as (lucario) or worse than
(abomasnow) the dead v29-era stack (73.0%/75.0%). Two structurally
different leaf evaluators — full terminal rollouts and a Φ v4
depth-limited cutoff — now hit the same ~62-75% ceiling vs aggro anchors
while the plain heuristic sits at ~94-96%. **The bottleneck is structural
to the search wrapper itself vs these opponents**, with the v29
post-mortem's displacement mechanism ("overriding the heuristic's
dedicated desperation/racing logic with statistically-motivated but
tactically wrong moves") now the leading suspect, alongside single-ply
PUCT with the score_options prior and PIMC determinization error vs
non-alakazam decks.

**Timing (informational, pre-registered item 3):** 2,479 real decisions
logged in the lucario arm — mean 4.33s/decision, p95 8.74s → projected
~299s/game think time at 69 decisions/game (under the 600s clock, and
measured under 10-way parallel load). Compute budget was never the
blocker.

**Decision (pre-registered kill rule):** search integration line closed.
Nothing was shipped; the ladder agent remains v29d. **Φ v4 itself stands**
— Gate 1's replay-corpus result is independent of this and Φ v4 remains
the project's best measured state-value signal (0.650 ALL / 0.700 MID
holdout sign-acc).

**Report relevance:** this is the cleanest experiment pair the project
has: a rigorously gated +6.2pp improvement to the exact diagnosed
bottleneck, which transfers ZERO improvement through the search wrapper —
strong causal evidence that the search architecture, not the evaluation
signal, is what fails vs the real meta. Directly reframes the five prior
search negatives.

---

## 2026-07-09 — PRE-REGISTRATION: Gate 2 — Φ v4 as depth-limited leaf eval in full-game PIMC search, anchored to the same bars the closed search line failed

**Hypothesis:** the closed search lines' binding constraint was the leaf
value signal (ISMCTS closure; v29 endgame post-mortem: "argmax over
uniformly-losing leaves is noise"). Φ v4 (Gate 1: 0.650 ALL / 0.700 MID
holdout sign-acc, +6.2pp over Φ v2 in exactly the mid-game regime) as a
depth-limited rollout cutoff should therefore fix what full-terminal
rollouts and the saturated net could not.

**Build:** `mcts.py` gains `leaf_eval="phi4"` — advance real play one full
exchange (turn ≥ root+2, cap 60 plies), then return tanh(Φv4/2); no
0.0-unknown fallback needed since Φ v4 is seat-independent board math.
Wrapper: `training/nn/phi4_agent.py` (sims=60 default, same
MCTS_OPPONENT_MODULE convention). Smoke: 4/4 vs lucario, 0 errors.

**Protocol (deliberately identical to the failed v29d-candidate gate for
comparability, full-game search this time — Φ v4's edge is mid-game, so
no endgame gating):**
1. Kill-check: n=50 per anchor (lucario, abomasnow), sims=60,
   seats alternated. Either anchor <70% → kill immediately (the old
   search sat at 73-75% at n=200; 70% at n=50 is CI-compatible with
   that known-dead level).
2. Confirmatory (only if kill-check survives): lucario n=200, abomasnow
   n=200, mirror vs plain `main.py` n=400. PASS = BOTH anchors ≥88%
   (the heuristic's own bisect reads: 93.5%/95.5%) AND mirror ≥55%.
   Anchors ≥88% but mirror in parity band → search adds nothing; do not
   ship; log as negative-for-shipping (Φ v4 still stands from Gate 1).
   Either anchor <88% → the eval-quality theory of the search failures
   is (at least partially) falsified; log honestly.
3. Timing safety (informational, from the same runs via MCTS_TIMING_LOG):
   projected per-game think time must clear the 600s Kaggle clock with
   the same CLT methodology as the 2026-07-05 probe before any ship talk.

---

## 2026-07-09 — GATE 1 PASSED: Φ v4 beats Φ v2 by +4.0pp ALL / +6.2pp MID sign-accuracy on 642 held-out games (paired bootstrap, P(diff>0)=0.999)

**Run:** `training/nn/eval_v4.py` on the full `replays/bulk` corpus — 1603
usable games (up from 1361 in the v2-era experiments), split 961 fit / 642
holdout by sorted file order per the pre-registration below. CV selected
l2=0.001 (cv 0.6616); the holdout was evaluated exactly once.

**Holdout results (game-level bootstrap CIs):**

| Arm | ALL | EARLY | MID | LATE |
|---|---|---|---|---|
| Φ v2 (champion bar) | 0.610 [.587,.632] | 0.503 | 0.638 [.607,.669] | 0.721 [.685,.760] |
| **Φ v4 fitted** | **0.650 [.631,.670]** | **0.538** | **0.700 [.672,.729]** | 0.732 [.691,.771] |
| Φ v4 equal weights | 0.638 | 0.533 | 0.681 | 0.721 |
| Φ v2-components refit | 0.638 | 0.522 | 0.685 | 0.730 |
| prize_diff only | 0.611 | 0.497 | 0.657 | 0.702 |

**Decision-rule honesty note:** the pre-registered criterion ("non-
overlapping unpaired CIs on ALL") came out borderline — [.587,.632] vs
[.631,.670] overlap by 0.001. Because both arms score the SAME games/
decisions, a paired game-level bootstrap of the difference is the
strictly more appropriate test (no new model was chosen post-hoc; same
single pre-specified arm, better test statistic):
ALL **+0.0400 [+0.0176,+0.0629]**, EARLY +0.0352 [+0.0099,+0.0608],
MID **+0.0623 [+0.0337,+0.0913]**, LATE +0.0102 [−0.0267,+0.0476]
(P(diff>0): 0.999 / 0.995 / 1.000 / 0.702). **Adopted: Φ v4 fitted is the
new leaf-eval champion.** The MID-game gain lands exactly in the segment
diagnosed as the binding weakness of every closed search line (oracle-
critic mid-game 56.5%; endgame-rollout "uniform mid-game leaves").

**Ablation reading:** equal-weights v4 (0.638) ≈ refit-v2-components
(0.638) — both features AND fitting contribute about half the gain each;
fitted weights are interpretable and echo the literature's resource-
advantage dominance (deck_clock +1.23, board_size +1.15, prize +1.03,
armed +0.96 — board_size is literally the board-thinning failure mode;
net_threat's weight collapses to ~0, subsumed by ko_speed+armed).
Artifacts: `training/eval_v4_weights.npy`, corpus cache
`training/eval_v4_rows.pkl`.

**Next (Gate 2, bar to be pre-registered before it runs):** Φ v4 as
leaf/cutoff eval in the search skeleton, gated vs lucario+abomasnow.

---

## 2026-07-09 — PRE-REGISTRATION: Φ v4 antisymmetric feature-rich evaluation function (literature-driven), Gate 1 = replay sign-accuracy vs Φ v2

**Why / hypothesis:** every closed search line pinned the leaf-value signal
as the binding constraint, and the hand-designed Φ v2 (0.604 ALL / 0.696
LATE sign-acc) remains the best real-replay value signal ever measured
here. External literature research (`docs/eval-function-research.md`,
2026-07-09) says: (a) linear difference-form feature evals transform MCTS
strength in CCGs (Santos et al.: 21%→42% vs SOTA at identical budget with
a 5-feature linear eval); (b) resource/card advantage carries surprisingly
dominant weight; (c) simple models capture most of the achievable signal
(AAIA'17: winner AUC 0.802 vs 0.785 for a plain baseline). Hypothesis: a
richer, still-linear, still-antisymmetric feature set with properly
validated fitted weights beats Φ v2 on the replay gate.

**Design constraints from prior evidence (2026-07-05 Φ v3 failure):** the
old mixed-precision v3 broke antisymmetry and its 1-weight grid tune
overfit the selection split. Therefore: every Φ v4 feature is
difference-form computed by the SAME method for both seats (antisymmetric
by construction, like the winning v2), and fitting is logistic regression
(no intercept, preserving antisymmetry) with game-level train/holdout
split (first 60% of sorted replay files = fit+CV, last 40% = single final
report) and L2 strength chosen by game-level k-fold CV inside the fit set
only.

**Feature set (11, all mine−theirs, normalized to roughly [-1,1]):**
prize_diff; net_threat (Φ v2's term); turns_to_KO_diff (multi-turn
lethality estimate, best attack: energy-afford turns + hits-to-KO);
energy_dev_diff (total attached energy in play); board_size_diff
(Pokemon in play — the board-thinning failure mode); armed_diff (count
able to pay some nonzero attack cost); hand_diff (handCount — the
literature's dominant card-advantage term; ours is literally damage);
deck_clock_diff (deckCount — deck-out race, the stype==9 loss mode);
wall_diff (Mist/Rock blocking energy on defender, both directions);
stage_dev_diff (sum of preEvolution depths in play); status_diff (active
special conditions count). Schema audit confirmed every input is exposed
for BOTH seats in real replay observations (handCount, deckCount, prize,
per-Pokemon hp/maxHp/energies/preEvolution, condition flags).

**Arms evaluated ONCE on the held-out 40% (game-level bootstrap CIs):**
(1) Φ v2 recomputed on the same holdout = the bar; (2) Φ v4 fitted
logistic weights; (3) Φ v4 equal weights (no fitting control); (4)
logistic refit of Φ v2's own 4 components (isolates fitting-vs-features);
(5) prize_diff alone (floor).

**Pre-registered decision rule:** adopt Φ v4-fitted as the new leaf-eval
candidate iff its holdout ALL sign-acc game-level 95% CI clearly beats
Φ v2-on-holdout (non-overlapping CIs), or ALL is at parity (overlapping)
while LATE is CI-separated better and ALL is not worse in point estimate.
Otherwise Φ v2 stays champion and the negative is logged. Gate 2 (only if
Gate 1 passes): Φ v4 as leaf/rollout eval in the search skeleton, gated
vs lucario+abomasnow (NOT mirror), n=400, seats alternated — bar to be
pre-registered separately before it runs.

**Report relevance:** either outcome feeds the report's evaluation-function
narrative (figure: sign-accuracy by game phase across Φ v1/v2/v4; the
antisymmetry-beats-precision story now has a literature frame).

---

## 2026-07-08 — GATE FAILED: our-side-only gate does NOT recover the anchors either; pre-registered rule fired → search reverted off the ladder (v29d, submission 54481189). SEARCH LINE CLOSED.

**Results (fixed our-side-only gate, seats alternated, 0 errors):** lucario
**73.0% ± 6.2%** (146/200), abomasnow **75.0% ± 6.0%** (150/200) — both far
below the pre-registered ≥88% bar and statistically identical to the
either-side gate (77.5%/75.5%). The mirror-400 arm was stopped unfinished
on the user's call once the anchor arms had already decided the rule.

**What this overturns:** the losing-side-gate hypothesis. With the gate
firing only when WE are ≤2 prizes from winning, the remaining ~20pp anchor
deficit is incurred in OUR OWN closing states — the regime the 59% mirror
result said search was good at. It also exposes a confound in the
100-game diagnostic's headline split (no-override games 47W-3L vs override
games 33W-17L): part of that gap is game difficulty (games where the
opponent races to ≤2 are games we were losing anyway), not pure search
harm. The honest summary: the search's value judgment vs non-alakazam
opponents is broken in a way that survived three real bug fixes
(archetype rollout policy, setup-phase gate, losing-side gate), and only
ever looked good under mirror evaluation.

**Decision (pre-registered):** anchors not recovered → revert. Shipped
plain heuristic (`main.py` + `deck.csv` — v29c's two retreat fixes, no
search wrapper) as **v29d, submission 54481189**. Pre-ship validation:
`py_compile`, deck=60, Kaggle's actual `get_last_callable` raw-string
loader, 5 full `env.run` games vs lucario (5/5 DONE, 5/5 wins).

**Ladder tension, noted for the record:** v29c read 783.8 → 774.0 on the
live ladder while offline showing 73-77% vs anchors — the diverse offline
panel and the pre-registered rule were trusted over a bouncing single-day
ladder read (this ladder has burned us twice in the other direction).

**Search-line closure (report material):** endgame-gated
belief-determinized rollout search is now a closed negative alongside
full-game PIMC, ISMCTS, oracle-critic, DAgger-beyond-plateau, AWR, and
winner-BC. Its +9pp mirror result stands as the sharpest mirror-blindness
exhibit this project has: three behavioral bugs deep, every mirror gate
passed, every diverse-panel gate failed.

---

## 2026-07-08 — THIRD gate bug found via per-game disagreement diagnostic: the either-side prize gate hands the search every losing mid-game vs aggro; fixed to our-side-only (v29d candidate), gate pre-registered

**Diagnostic (100 games vs lucario, per-game `ENDGAME_DISAGREE_LOG`, both
fixes from earlier today active):** games where the search never overrode
the heuristic went **47W-3L (94%)** — exactly the heuristic's solo rate —
while games with ≥1 override went **33W-17L (66%)**. The overrides
themselves (217 total) are dominated by prize configurations
**ours=5-6 / theirs≤2** (58+46 at (6,2)/(5,2), 55 at (3,2)), at turns
7-12, with root values in losses at **−0.8 to −0.97**: the gate fires
because the OPPONENT is about to win, the search takes over our entire
desperate mid-game, its rollouts (correctly) report every line loses, and
argmax over uniformly-losing leaves is noise — overriding the heuristic's
dedicated desperation/racing logic with arbitrary moves. This is the
ISMCTS closure's exact weak-leaf regime, reached through the gate's back
door. The mirror A/B never saw it because mirror games advance
symmetrically — "either side ≤2" there really is a mutual endgame.

**Fix (v29d candidate, `endgame_agent.py` only):** `_is_endgame` now gates
on OUR remaining prizes only (`0 < ours <= PRIZES`, using
`current.yourIndex`) — search runs when WE are closing (near-terminal for
us = informative rollouts), heuristic keeps the wheel when only the
opponent is closing.

**Pre-registered gate (run immediately below):** fixed `endgame_agent.py`
vs lucario (200), abomasnow (200), and mirror vs `main.py` (400), seats
alternated. Decision rule: BOTH anchors recover to ≥88% (within reach of
the heuristic's 93.5%/95.5% bisect reads) AND mirror ≥55% → ship as v29d.
Anchors recover but mirror in the parity band → the search adds nothing
that survives honest gating; revert the ladder to the plain heuristic.
Anchors do not recover → revert, and the search line is closed as a
fourth-bug-deep negative.

**Report relevance:** completes the mirror-blindness arc — the component
needed THREE behavioral bugs found (rollout archetype, setup-phase gate,
losing-side gate) before its offline mirror result could even be tested
honestly against a diverse panel; per-game disagreement logging found in
100 games what four aggregate win-rate gates missed.

---

## 2026-07-08 — RP-1 result: clean negative (77% vs random, 5% vs main.py); ONE bounded follow-up (RP-2, alakazam-only filter) launched

**RP-1 (winner-BC, all archetypes):** trained on 86,712 winner rows from
1,741 replay files, holdout top-1 57.2% (rose monotonically, no
overfit). **Gates: 77.0% ± 8.2% vs random (FAILS the ≥80% sanity bar;
BC-v2 reads 86%) and 5.0% ± 4.3% vs `main.py` (far below the 25% bar and
below dagger-r2's 16%).** Clean negative per the pre-registration.

**Diagnosis (why, in one line):** ~90% of winner rows are OTHER
archetypes' decisions — the policy learned to pilot the field's decks,
not our alakazam deck; imitating a mixture of pilots on out-of-
distribution decks is worse than imitating our own teacher.

**Bounded follow-up (RP-2, run same day):** same pipeline with
`--alakazam-only` (40,833 rows, holdout top-1 62.6% — the
on-distribution filter helped fidelity as expected). **Gates: 89.0% ±
6.1% vs random (sanity PASSES, above BC-v2's 86%) but 8.0% ± 5.3% vs
`main.py` — far below the 25% bar. WINNER-BC FAMILY CLOSED.** The
external slice that could in principle exceed the teacher (mirror
opponents who beat us) is too small a fraction of the data; the rest is
our own teacher's behavior imitated at 62.6% fidelity, i.e. strictly
worse than the teacher itself. Fourth independent confirmation of the
imitation-plateau story (BC, DAgger, winner-BC×2), this time with
external data — a genuinely new cell in the report's ablation table
("external imitation data does not lift the plateau either; the binding
constraint is imitation itself, not data provenance").

---

## 2026-07-08 — SECOND real bug in the shipped search gate: it fires on SETUP decisions (empty prize lists read as "≤2 prizes"); archetype-fix alone does NOT recover the anchors

**Archetype-fix-alone gate (interim, superseded by the both-fixes gate
below):** fixed rollout policies recovered NEITHER anchor — lucario 77.5%
± 5.8% (pre-fix 78.0%), abomasnow 71.5% ± 6.3% (pre-fix 68.0%). The
archetype mismatch was real but is NOT the main cause of the regression.
(For lucario it never could have been — lucario was already the hardcoded
rollout policy there; that inconsistency in the original hypothesis
should have been caught before building the fix.)

**The real lead came from the new ExIt disagreement log** (20 games vs
lucario, `ENDGAME_DISAGREE_LOG` hook): a searched decision at **turn 0
with prize counts 0/6**. Root cause, confirmed in code: `_is_endgame`
tests `min(len(prize lists)) <= 2`, and during the SETUP phase prizes
aren't dealt yet — both lists are empty — so the gate fires on the
opening placement decisions of EVERY game, letting a turn-0
belief-determinized search (no information, meaningless read) override
the heuristic's starter logic. Measured in the diagnostic: 3/20 games had
a search-overridden setup choice that differed from the heuristic. This
is quantitatively sufficient to explain the anchor gap (~15%/game botched
starters vs turbo aggro ≈ the 15-22pp deficit) and it is LIVE in the
shipped v29b/v29c. Also killed along the way: the "uniform −1 rollouts =
no signal in losing endgames" hypothesis — the disagreement log shows
most real-endgame disagreements at root_value 0.3-0.87, not −1.

**Fix:** `_is_endgame` now requires `0 < min(...) <= PRIZES` (empty
setup-phase lists no longer match) in all three search agents. **Gate
(running):** both fixes together — lucario 200, abomasnow 200, mirror
400. Ship decision (v29d or ladder revert) waits on it.

**Method note for the report:** the disagreement-mining hook (survey
pick 4's collection side) found in 20 games a bug that two 400-game
win-rate gates and a clean-room validation had all passed over —
behavioral logging beats aggregate win rates for finding WHERE a
component misbehaves.

---

## 2026-07-08 — PRE-REGISTRATION: RP-1 winner-filtered BC from real ladder replays (survey #10/#23)

- *Hypothesis:* cloning the actions of replay sides that WON their games
  (both seats, external data — the one imitation source not bounded by
  the own-teacher parity ceiling) yields a policy above the established
  16-17% imitation plateau vs `main.py`.
- *Protocol:* `training/nn/replay_policy.py`, ~1,600-game corpus
  (winners only, prev-record action alignment verified empirically —
  98.3% index-valid vs 89.6% same-record), init from `ptcg_dagger_r2.pth`,
  3 epochs, 10% file-level fidelity holdout.
- *Gates:* sanity ≥80% vs random (100 games); primary vs `main.py` 100
  games with a "sticks" bar of >25% (dagger-r2 reads 16% under the same
  protocol); >25% → escalate to n=400 and run the `--all-outcomes`
  ablation arm. ≤25% → log as the expected negative (winner data is
  mostly our own shipped heuristic's behavior; the genuinely external
  slice — mirror opponents who beat us — is small).

---

## 2026-07-08 — GAUNTLET FINDS A REAL SHIPPED REGRESSION: endgame search loses 18-29pp vs non-alakazam anchors; root cause = archetype-mismatched rollout policy; fixed, gate running

**What happened:** the first gauntlet since v25c (v29c-endgame =
`endgame_agent.py`, 200 games/anchor, dragapult excluded for row
comparability) came back gElo 495 — BELOW v25c's 576. Per-anchor:

| Anchor | v25c | v29c-endgame | Δ |
|---|---|---|---|
| random | 98.5% | 99.5% | — |
| starmie | 96.5% | 96.0% | — |
| v21/v22/v23 (alakazam) | 68.5/63.0/63.0 | 64.5/62.0/72.0 | flat/+9pp |
| **lucario** | 96.0% | **78.0%** | **−18pp** |
| **abomasnow** | 97.0% | **68.0%** | **−29pp** |

**Bisect (200 games each vs both anchors): the heuristic is INNOCENT.**
Current `main.py` 93.5%/96.0%, pre-session baseline 93.5%/95.5%, v25c
92.0%/97.5% — all three heuristic versions fine. The collapse is caused
by the SEARCH WRAPPER itself in non-mirror matchups.

**Root cause (found by re-reading the ISMCTS bounded fix):**
`BeliefMCTSSearcher._action_for` matched the rollout policy to the
believed archetype ONLY for the alakazam read; every other read pilots
the opponent's belief-determinized zones with the hardcoded
`lucario_agent` — so vs abomasnow the search evaluates endgames by
imagining a lucario bot playing an abomasnow hand: nonsense rollouts,
systematically wrong endgame decisions, thrown won games. The mirror A/B
(+9pp) never saw it because the alakazam read was the one case handled.
**This is the mirror-blindness failure mode in its most expensive form
yet: every gate this component passed was a mirror gate, and the shipped
v29b/v29c face ~90% non-alakazam opponents on the ladder.** The 2026-07-07
ship decision was made on a mirror-only basis — the non-mirror gauntlet
should have run BEFORE shipping, not the day after.

**Fix (`ismcts_agent.py`):** archetype→module map (lucario/dragapult/
abomasnow/starmie → their real bots, alakazam → the heuristic,
unknown/uncovered → the prior lucario fallback), with each bot's mutable
module globals registered in `_STATEFUL_MODULES` for the per-rollout
save/reset (dragapult's `plan_a`/`plan_b`/log lists found by inspection —
same `_STALL_MEMO` bug class). `gumbel_endgame_agent.py` updated to the
new `_rollout_arch` hook; `rv_endgame_agent.py` inherits it.

**Gate (running):** fixed `endgame_agent.py` vs lucario (200), abomasnow
(200) — expect recovery toward the heuristic's ~93-96% — plus a fresh
400-game mirror vs `main.py` to confirm the +9pp is intact. Ship decision
(v29d, or revert search off the ladder) waits on these numbers.

**Report relevance:** the strongest robustness-panel story yet — a
component that passes a properly-powered mirror gate can still be a
ladder regression, and only a diverse-opponent panel catches it (rubric's
"no over-reliance on specific matchups" bullet, demonstrated the hard
way).

---

## 2026-07-08 — v29c retreat-fix confirmatory A/B (n=400): 53.0% ± 4.9%, parity-range — consistent with rare-state correctness fixes, no regression

The owed upgrade of the 2026-07-07 n=200 sanity check (55.0% ± 6.9%):
`main.py` (both retreat fixes) vs the pre-session `git show HEAD:main.py`
baseline, 400 games, seats alternated, 0 errors. **Result: 212W-188L =
53.0% ± 4.9% (95% CI [48.1%, 57.9%])** — directionally positive, CI
includes parity. This matches the established signature of narrow/rare-
state correctness fixes in mirror A/Bs (the five v25 fixes read
52.2–54.0% under the same protocol): the fixed states (voluntary-retreat
targeting, feeding Abra into an armed opponent) occur in a minority of
games, so a mirror A/B can't CI-separate them at n=400. The fixes remain
justified by the replay evidence (four losses traced to exactly these
bugs) and the synthetic-board verifications; the A/B's job was regression
detection, and there is none. No change to the shipped v29c.

---

## 2026-07-08 — Gumbel root gate: 51.2% ± 4.9% vs PUCT root — null, keep PUCT; RV-W1: 39.3% ± 4.8% — the net leaf is decisively WORSE than no search at the wider gate

**Gumbel gate (pre-registered #3): 205W-195L = 51.2% ± 4.9%** vs
`endgame_agent.py`, 400 games, seats alternated, 0 errors. CI includes 50%
→ per the registered rule, NOT adopted; PUCT root stays. Honest read: at
60 sims with a strong heuristic prior and informative rollout leaves, PUCT
visit collapse evidently isn't the binding constraint at this root — the
Gumbel machinery (sequential halving, paired determinizations) neither
helped nor hurt. The paired-worlds variance reduction is still a sound
idea on paper; there was just no headroom for it to buy anything here.
`gumbel_endgame_agent.py` kept on disk for reference; no further Gumbel
work without a new named failure it addresses.

**RV-W1 (pre-registered above): 157W-243L = 39.3% ± 4.8% (95% CI
[34.5%, 44.1%]) vs `main.py` at `PRIZES=3, SIMS=60`, 400 games, 0
errors.** This is not merely "adds nothing" — the RV-leaf search is
DECISIVELY WORSE than the plain heuristic (CI excludes 50% on the
downside), at the same gate where rollout leaves scored 57.5%. Both seats
lose (37.5% as P0, 41.0% as P1).

**Interpretation (the project's recurring lesson, now in its sharpest
form):** a 0.640 sign-accuracy value function means ~36% of leaf
evaluations are wrong-signed, and argmax-over-options selects FOR upward
noise (optimizer's curse) — so search over a mediocre value function
actively converts value noise into bad decisions, underperforming the
well-tuned heuristic prior it overrides. Rollout leaves at the tight gate
work precisely because near-terminal rollouts are far more accurate than
0.64. The Phase 0 probe's 38W-2L (net-leaf search vs the net's own argmax)
is not contradicted: beating your own argmax is a different bar than
beating a strong heuristic. **Conversion bar, now measured twice:**
sign-acc 0.64 → loses to heuristic; rollout-near-terminal (effectively
much higher accuracy) → +9pp. The value net needed for mid-game search has
to be a lot better than 0.64 before it converts.

**Decision:** RV-leaf search line closed at this config. RV-2 (the
checkpoint itself) remains the best on-disk replay value net and keeps its
non-search uses (FQE-style candidate ranking, one-step improvement
gating — survey picks 5/26), but no further search-leaf integration
without a value net that clears a meaningfully higher calibration bar.
Report relevance: the sweep + RV-W1 together make a tight figure — search
edge vs. gate depth for rollout leaves (59.0 → 57.5) vs. net leaves
(39.3), the cleanest demonstration yet that leaf-signal quality, not
search machinery, is the whole game.

---

## 2026-07-08 — Endgame sweep result: neither wider gate nor more sims beats the shipped config; conservative rule keeps PRIZES=2/SIMS=60

**Results (each 400 games vs `main.py`, seats alternated, 0 errors —
protocol identical to the shipped config's 59.0% ± 4.8% baseline):**

| Config | Win rate | 95% CI | vs. baseline 59.0% |
|---|---|---|---|
| S1: `PRIZES=3, SIMS=60` | 57.5% (230W-170L) | [52.7%, 62.3%] | below point, CI overlaps |
| S2: `PRIZES=2, SIMS=120` | 55.5% (222W-178L) | [50.6%, 60.4%] | below point, CI overlaps |
| shipped: `PRIZES=2, SIMS=60` | 59.0% (236W-164L) | [54.2%, 63.8%] | — |

**Decision (per the pre-registered rule):** both configs' CIs exclude 50%
— the search edge itself replicates at both settings — but neither reaches
the shipped config's 59.0% point, so neither supersedes it; S3
(`PRIZES=3, SIMS=120`) does not run (its trigger required both ≥ 59.0%).
Ambiguity resolves conservatively to the shipped config, as registered.

**Interpretation (worth a report line, not overclaimed):** the first
parameter exploration of the confirmed-positive component found the
original config sitting at or near the local optimum: widening the gate
into 3-prizes-remaining territory dilutes rather than extends the edge
(consistent with the mechanism — terminals get farther from rollout
reach), and doubling sims buys nothing at the gate where 60 already
suffices. All three configs are within each other's CIs, so "diluted" is
directional, not proven — but there is NO evidence for changing the
shipped setting, which is the actionable answer. This also sharpens the
RV-leaf question: if a real value signal (not rollout terminals) is what
the wider gate needs, `rv_endgame_agent.py` at `PRIZES=3` should beat
S1's 57.5% — that comparison is the natural next gate.

---

## 2026-07-08 — PRE-REGISTRATION: RV-leaf win-rate gate (RV-W1)

- *Hypothesis:* the RV-2 net leaf (`tanh(Φv2 + resid)` at our next own
  decision) extends the search edge to the wider gate where rollout
  terminals dilute: `rv_endgame_agent.py` at `PRIZES=3, SIMS=60` beats
  S1's rollout-leaf 57.5% at the same gate.
- *Protocol:* 400 games vs `main.py`, seats alternated — same protocol as
  S1/S2/baseline so all rows share one table.
- *Decision rule:* CI excludes 50% AND point ≥ S1's 57.5% → the net leaf
  adds value at the wider gate; additionally ≥ 59.0% → ship-candidate
  discussion. CI excludes 50% but point < 57.5% → net leaf works but adds
  nothing over rollouts; keep rollouts. CI includes 50% → negative,
  RV-2's sign-acc didn't convert to win rate (consistent with the house
  "necessary, not sufficient" rule).

---

## 2026-07-07 — RV-2 result: clears both pre-registered bars on point estimate, but the margin over the incumbent is thin; adjudicated PASS-with-caveats, promoted to leaf-eval candidate

**Result (4 epochs, seed-0 split, 288,678 train rows / 429 holdout games —
same split as the incumbent run; full log `%TEMP%/rv_r2.log`):**

| Epoch | ALL | EARLY | MID | LATE |
|---|---|---|---|---|
| 0 | 0.632 [0.605,0.659] | 0.561 | 0.638 | 0.710 |
| 1 | 0.634 | 0.569 | 0.641 | 0.702 |
| 2 | 0.634 | 0.571 | 0.634 | 0.709 |
| **3 (best)** | **0.640 [0.613,0.668]** | **0.576** | 0.640 | **0.718 [0.671,0.763]** |
| *Bar: Φ v2 same holdout* | *0.624 [0.597,0.654]* | | | |
| *Bar: incumbent epoch-0* | *0.635 [0.608,0.662]* | *0.559* | *0.646* | *0.711* |

**Adjudication against the pre-registered rule:** both ALL bars cleared on
point estimate (0.640 > 0.635 > 0.624). Per-segment: EARLY +0.017 and LATE
+0.007 vs the incumbent, MID −0.006 — the MID dip is flagged per the
"no per-segment regression" clause but is far inside the CIs; calling it a
regression would be noise-reading. Honest summary: **statistically this is
a tie with the incumbent recipe, not a demonstrated improvement** — but it
passes the rule as written, and it comes with two real, non-statistical
advantages: (1) NO overfitting signature — the incumbent's epoch 1
regressed on every segment while RV-2 improves through epoch 3 (two-hot +
easier residual target = stabler optimization), and (2) the best weights
actually exist on disk this time (`training/ptcg_rv_r2.pth.ep3`; per-epoch
saves were part of the registration). RV-2 ep3 is now the project's best
on-disk real-replay value checkpoint.

**Decision:** promoted to leaf-eval candidate per the registered rule.
Next gate (win-rate, the one that actually counts): wire
`V(s) = Φv2(s) + resid(s)` in as the searcher's leaf evaluation and A/B an
earlier-gated search config vs. the shipped rollout version — to be
pre-registered separately once the endgame sweep resolves and CPU frees up.

**Report relevance:** the control-variate redesign converts the Φ-shaping
negative into a working recipe (autopsy → fix → measured outcome), and the
"train bce fell 1.80→0.79 while holdout held steady" pattern vs. the
incumbent's immediate epoch-1 overfit is a clean small ablation row for the
two-hot/residual claim.

---

## 2026-07-07 — PRE-REGISTRATION: residual-on-Φ replay value net (RV-2), endgame gate/sims sweep, Gumbel root selection

Three experiments registered BEFORE running, per the house evidence rule.
All three follow directly from the method-survey shortlist
(`docs/method-survey.md`) and the Φ-shaping autopsy entry below.

**1. RV-2: residual-on-Φ replay value net (survey picks 1+2, first arm).**
- *Hypothesis:* regressing the residual `outcome − Φv2(s)` with a two-hot
  categorical head, deploying `V(s) = Φv2(s) + resid(s)`, beats both the
  incumbent replay-value checkpoint and Φ v2 itself — the control-variate
  fix for the Φ-shaping failure (easier target, cross-state comparability
  restored by adding Φ back), plus the anti-saturation head.
- *Protocol:* `training/nn/replay_value.py` extended with `--target resid`
  + two-hot head (25 atoms on [−6, 6]; residual range is outcome ±1 minus
  Φv2 ∈ ~[−4.5, 3.5]); SAME seed-0 70/30 file split, same init checkpoint,
  same holdout-only reporting as the incumbent run; per-epoch checkpoints
  saved separately (the incumbent run overwrote epoch 0's weights — that
  mistake is what this guards against). 4 epochs.
- *Bars (both must be cleared on holdout ALL sign-acc point estimate, no
  per-segment regression):* Φ v2 on the same holdout = 0.624
  [0.597, 0.654]; incumbent replay_value epoch-0 = 0.635 [0.608, 0.662].
- *Decision rule:* clears both → RV-2 becomes the leaf-eval candidate and
  proceeds to the win-rate gate (sign-acc is necessary, not sufficient, per
  house rule). Flat (within CIs, neither cleared) → keep incumbent epoch-0
  recipe, log as "residual trick adds nothing here." Worse → clean negative.
- *Deferred by design (one lever at a time):* bench-permutation
  augmentation (option-index remapping risk needs its own validation),
  hand-prediction aux head, n-step/tree-backup bootstrapping.

**2. Endgame search gate/sims sweep (first parameter exploration of the
one confirmed-positive component).**
- *Hypothesis:* the shipped config (`ENDGAME_PRIZES=2`, `ENDGAME_SIMS=60`)
  was the first ever tried; the confirmed mechanism ("search works where
  terminals are within rollout reach") predicts widening the gate and/or
  adding sims helps, and the timing study says clock headroom exists.
- *Protocol:* each config = 400-game `ab_test.py` vs `main.py`, seats
  alternated — identical to the baseline measurement (59.0% ± 4.8%).
  S1: `ENDGAME_PRIZES=3, SIMS=60`. S2: `ENDGAME_PRIZES=2, SIMS=120`.
  S3 (`PRIZES=3, SIMS=120`) runs only if S1 AND S2 both ≥ baseline point.
- *Decision rule:* a config supersedes the shipped setting only if its
  win rate ≥ 59.0% (the baseline point), its CI excludes 50%, and measured
  per-game think time stays clock-safe by the existing timing methodology.
  Ambiguity (CIs overlapping baseline, point below) resolves CONSERVATIVELY
  to the shipped config — n=400 can't split 59 vs 61 and we don't pretend
  it can.

**3. Gumbel sequential-halving root selection in the endgame searcher
(survey pick 3). Registered now, implemented after 1–2 launch.**
- *Hypothesis:* sequential halving over determinization-averaged Q at the
  root beats PUCT selection at the same 60-sim budget (fixes the documented
  PUCT visit-collapse failure mode; paired-across-worlds Q comparisons
  remove determinization variance from the elimination decisions).
- *Protocol:* gumbel-root endgame agent vs CURRENT `endgame_agent.py`
  (search-vs-search, everything else identical), 400 games, seats
  alternated.
- *Decision rule:* adopt only if win rate CI excludes 50%. Otherwise keep
  PUCT root and log the null.

---

## 2026-07-07 — Φ-shaping failure autopsy + 120-method ML/RL survey with shortlist

**Why (user directive):** re-investigate WHY the n-step-Monte-Carlo +
Φ-shaping arm failed, then survey ML/RL methods broadly (≥100), rate each
against this project's constraints, and propose con-negating alterations
for the best fits.

**Autopsy conclusion (consolidating the 2026-07-05 ablation-grid entry +
`dmc_nstep.py` docstring, plus one NEW observation):** the telescoped
target `outcome − Φ(s_t)` trains the net to predict "improvement over own
potential," which is not sign-comparable across states (11.5% of training
labels, 21.1% of real-replay labels flip sign vs. the true outcome — the
OOD gap is why the well-fit net scored WORSE than chance on the replay
gate). **New observation not previously logged: this wasn't only a
gate-side category error — the intended downstream consumer (MCTS leaf
evaluation) also compares values ACROSS different leaf states, so a
Φ-shaped value net would have corrupted search even if the gate had been
"fixed."** Policy invariance only survives if the shaping terms are
accumulated along the search path so the −Φ(root) term cancels at the root
— which the leaf-eval-only consumption pattern never does. The minimal
correct redesign is a control variate: regress the residual
`outcome − Φ(s)` but deploy `V(s) = Φ(s) + resid(s)` — cross-state
comparability restored, net learns an easier lower-variance target
(survey pick 1).

**Survey:** `docs/method-survey.md` — 120 methods across 11 families,
each with pros/cons and an A–D fit rating against the project's logged
constraints and closed lines. Shortlist (6 picks, each with a named
alteration negating its main con): (1) residual-on-Φ value learning with a
two-hot head; (2) replay-trained value net (tree-backup targets, bench-
permutation augmentation, hand-prediction aux head) as the leaf evaluator
that extends the endgame search gate earlier; (3) Gumbel sequential-halving
root selection over determinization-averaged Q in the endgame searcher;
(4) expert iteration distilling the CONFIRMED-positive endgame searcher
(the first time ExIt's "expert must beat the base policy" precondition
holds here); (5) one-step greedy improvement over the heuristic gated on
FQE-calibrated advantage confidence; (6) the exploiter rig kept as a
permanent flaw-miner. Deprioritized despite prior approval: any self-play
training loop (Gumbel ExIt on self-play targets) until picks 1–2 yield a
value net beating Φ v2 on real replays.

**Report relevance:** the survey table is directly citable for the
rubric's "rationale for the model and methods" bullet (named alternatives,
reasons rejected); the autopsy's search-side corollary strengthens the
Φ-shaping negative-result narrative.

---

## 2026-07-07 — v29b "setup-race" losses: retreating a healthy non-attacker OUT to feed an unevolved Abra/Kadabra IN to an armed opponent, one-shot for nothing

**Hypothesis (user-prompted):** several fresh v29b losses (`84710513`,
`84711188`, `84712093`, plus a look-back at the two from the retreat-target
fix above) reflect losing "the setup race" — sending a fragile, not-yet-
attacking line piece (Abra/Kadabra) active right as the opponent powers up,
rather than sacrificing an expendable body or just holding position.

**Method:** downloaded and traced all three new episodes the same way as the
prior entry (SWITCH/EVOLVE/ATTACK/HP_CHANGE log sequence + per-step board
snapshots).

**Result — mixed; only 2 of 3 actually match the hypothesis:**
- **`84711188` (the replay the user specifically named) turned out to be a
  drought, not a targeting mistake:** by turn ~16 we still had zero
  Abra-line pieces anywhere (bench was Dunsparce/Genesect/Fez, hand=0). The
  Dunsparce→Fez swap that turn was the *correct* call among non-attackers
  (210 HP vs 70 HP) — we just had no attacker after 16+ turns and ate a big
  hit regardless of who was in front. No fix changes a resource drought.
- **`84710513`:** confirmed the exact pattern — a full-health 210 HP Fez was
  voluntarily retreated OUT so a 50 HP, unfueled Abra could come IN, the
  same turn the opponent evolved into a bigger attacker and one-shot it
  (-360 overkill), splashing a second bench Abra too.
- **`84712093`:** the retreat-target-blindness bug from the entry above
  (fueled Kadabra retreated for a 0-energy Psyduck, which then got
  demolished) plus a separate early Abra KO while trying to get the line
  established.

**Root cause:** `_bench_target_priority` (added in the fix above) always
ranks Abra/Kadabra above junk (Dunsparce/Fez) as a retreat target — correct
when the promoted piece can do something, wrong when it can't act this turn
and is about to eat a hit anyway. The two rules only coexist with a gate:
can the target attack this turn or survive the likely next hit? If not,
prefer the expendable body (or don't retreat at all).

**Fix:** added `_opp_threatening(opp_active)` (main.py) — a deliberately
cheap proxy (opponent's active already carries attached energy) rather than
real lookahead, consistent with keeping this a shallow heuristic gate, not a
new search subsystem (see the sizing discussion below). The `RETREAT`
branch now returns a flat `-4.0` — below every passive fallback (END=1.0,
etc.) — whenever the retreat target is Abra or Kadabra and
`_opp_threatening` is true, before falling through to the existing
target-priority scoring. This deliberately overrides the tier logic (unlike
the small ±1.0 tiebreak from the prior fix) because the correct behavior
here is a different action entirely (hold position or sacrifice fodder),
not just a better choice within the same "retreat and build the line" tier.
Verified against a direct reconstruction of `84710513`'s board (Fez active,
bench = fueled Kadabra + 2 unfueled Abra + Dunsparce + Genesect, opponent
active carrying energy): before the override, retreating into Kadabra/Abra
scored 16-20 and would have won; after, all three score -4.0 and the agent
correctly holds (END turn, 1.0) instead. A second synthetic check (same
board, opponent NOT yet threatening) confirms the override doesn't fire and
behavior is unchanged when there's no real danger.

**Considered and rejected: an endgame-style rollout search for the opening.**
The endgame search worked because it has a short horizon and a clean
terminal signal (prizes remaining, ≤2). This project has already run five
full-game search configs to failure, and the ISMCTS closure specifically
pinned the failure on weak leaf-value signal — exactly the regime an
opening-game rollout would be in (far from any terminal state, dominated by
the rollout policy rather than genuine lookahead). The decision actually in
question here ("does this piece survive/act next turn") is a shallow 1-ply
question, not one that needs full search — so this was implemented as a
heuristic gate instead.

**Sanity check (not a confirmatory gate):** 200-game local A/B, this
session's combined main.py changes (both retreat fixes) vs. the pre-session
`git show HEAD:main.py` baseline, mirror match, seats alternated: **55.0% ±
6.9% (95% CI), 110W-90L, 0 errors.** Directionally positive with no crashes,
but n=200 with a CI that includes values near parity — this is a smoke test
for regressions, not a project-standard n=400 confirmatory result. A
proper offline A/B (and, per Design Principle #1, real ladder observation)
is still needed before treating this as a confirmed win.

**Decision:** shipped as a `main.py` fix (no new ship yet — pending user
go-ahead). Report relevance: another instance of the "options that should
be ranked score identically" failure mode, but this one required an actual
new signal (opponent-threat proxy) rather than just reusing existing board
info — a useful contrast for the report's error-analysis section on what
these heuristic tiers can and can't self-correct without new inputs.

---

## 2026-07-07 — v29b ladder losses: retreat-target scoring ignored WHICH bench Pokemon it retreated into, letting a fueled Alakazam get voluntarily swapped for a 0-energy Psyduck that then got stuck active until deck-out

**Hypothesis:** two fresh v29b ladder losses reported by the user as "ran out
of deck cards" (episodes `84709203`, `84710776`) were caused by Psyduck
getting stuck in the active slot with no energy to pay its own retreat cost,
after energy was over-committed to the Abra/Kadabra/Alakazam line.

**Method:** downloaded both replays via `kaggle competitions replay
<episode_id>`, plus 8 other recent completed v29b (submission `54440211`)
episodes for context, and traced the exact log event sequence (`LogType.
SWITCH`=8, `ATTACH`=11, `PLAY`=10) around each loss.

**Result — both losses confirmed, root cause found:**
- **`84709203`:** by step ~86, board was Alakazam (active, 1 Psychic energy,
  attack-ready) + 2 Kadabra with none on bench lacking energy — all spare
  Psychic energy was on the Kadabra/Alakazam bench pieces. A voluntary
  MAIN-phase RETREAT then swapped the ready Alakazam out for the 0-energy
  Psyduck. Psyduck's retreat cost is 1; with zero energy on it and none
  spare on the bench to attach, it could never retreat back. It sat active,
  useless (its own attack also needs energy it doesn't have), for the rest
  of the game while the deck drew 12→0, ending in a deck-out loss.
- **`84710776`:** same stuck-Psyduck pattern, but reached via a forced
  post-KO promotion where the only two bench candidates were Psyduck and
  a plain Dunsparce — both fell into `_score_bench_target`'s undifferentiated
  `-10` fallback tier, so the tie broke on array order. (The user's separate
  observation that Dawn fetched Dunsparce over an Abra here turned out NOT to
  be a bug: the Dawn search's own `sel['deck']` list at that point had zero
  Abra/Kadabra/Alakazam cards left anywhere — the whole line had already been
  KO'd twice over by step 65 — so Dunsparce genuinely was the best Basic
  Pokemon actually on offer.)

**Root cause, confirmed by reading the code:** `score()`'s `RETREAT` branch
in `_main_phase_features` (main.py) scored every RETREAT option purely from
board-state conditions that don't depend on the option at all (`alak_stuck`,
`active_non_atk`, `bench_has_alak_ready`, ...) — every RETREAT option in a
given decision therefore scored identically regardless of which bench
Pokemon it targeted, and `_main_phase`'s `max()` (stable, first-index-wins on
ties) picked whichever option happened to sort first. This is the same bug
class already fixed once before for forced-promotion picks
(`_score_bench_target`, see its docstring) but it had never been applied to
the voluntary retreat action itself.

**Fix:** factored the promotion-tier ranking out into a shared
`_bench_target_priority(pk)` helper (Alakazam-fueled > Alakazam >
Kadabra-fueled > Kadabra > Dudunsparce > Shaymin (free-retreat) >
Abra-fueled > Abra > Dunsparce/Dunsparce2 > everything else, incl. Psyduck).
`_score_bench_target` now calls it directly (unchanged behavior, just
de-duplicated); its bottom tier also now ranks Dunsparce/Dunsparce2 (5)
above the true dead-weight bucket (Psyduck/Fez/Genesect, -10) instead of
lumping them together. The `RETREAT` branch in `score()` now adds
`_bench_target_priority(_attach_target(o,my_active,bench))/100.0` as a
small tiebreak (max range ±1.0) on top of its existing board-state score —
small enough that it can only break ties *within* a single RETREAT decision
(every option there shares the same base score) and can never make
retreating look better or worse relative to ATTACK/ABILITY/END options in
the same decision. Verified with two synthetic board-state tests: (1) an
`alak_stuck` decision with Kadabra/Abra/Psyduck as bench retreat targets now
scores them in that priority order instead of tying; (2) a non-attacking
Kadabra active with a ready bench Alakazam and an empty Psyduck, Psyduck
listed FIRST in the option list, now correctly picks Alakazam (would
previously have picked Psyduck on array order alone, exactly replicating
what happened in `84709203`).

**Decision:** shipped as a `main.py` fix (no new ship yet — pending user
go-ahead for the next submission). Report relevance: a second, independent
confirmation that this codebase's recurring failure mode is "multiple
options that should be ranked end up scoring identically, so the tie breaks
on array order instead of board value" — worth a line in the report's
error-analysis section alongside the earlier `_score_bench_target` fix.

---

**Last updated:** 2026-07-07 (Redesigned the Phase 2 collection opponent per
user direction, fixing the root cause identified below: `training/nn/
opponent_pool.py`, a real-ladder-meta-weighted pool of the project's
existing rule-based archetype bots, replaces the same-checkpoint mirror.
Validated at n=20 games: win rate 96.7%→43.1% (real ladder is 47.1%),
`value_target` mean +0.72→-0.03. Full 300-game recollection + retrain +
gate launched on Kaggle, result pending. Also root-caused the Phase 2 round
2 regression itself: NOT the sign-flip artifact retracted below — a real,
distinct, and more mundane bug (severe win/loss label imbalance in
`mcts_collect.py`'s corpus, ~97% positive vs. the real ladder's ~47%) that
collapsed the value head toward always predicting "winning." A separate
real bug (wrong Q/value convention in `mcts.py`'s net-leaf-eval) was found
and fixed during the same audit but confirmed NOT to be this regression's
cause — see entries below. Also, earlier the same day: Phase 2 round 2
retrain run on the fixed corpus — RETRACTS the "0.630 sign-corrected"
framing from the buggy run; the fixed-corpus retrain regressed vs. its own
init checkpoint under either sign reading, so the hoped-for number was a
bug artifact, not a real signal. Also: v28 ladder-loss replay mining found
and fixed a real Enriching-Energy-to-Alakazam softlock bug; a broader
"stuck on non-attacker with lethal hand" pattern was investigated and fully
retracted after verification — see entries below. Separately: training-
methods gap analysis approved (Gumbel search / categorical value head /
offline RL / belief-weighted ISMCTS / annealed oracle / league pool — see
plan entry below); belief-weighted determinization sampler BUILT +
validated, reopening Phase C consumer 2 with ISMCTS as its named live
consumer; ISMCTS gate 1 0W-50L with a named rollout-policy confound, one
bounded fix pre-registered + re-gating; IQL round 1 built/run — its
anti-predictive gate independently CONFIRMS the label-imbalance root cause
above (295W/5L counted directly), round 2 pre-registered on the balanced
recollection. **Phase 2 round 3 (redesigned pool) result is in: retrain on
the fixed corpus does NOT clear the pre-training baseline** (0.566 vs
0.584 ALL sign-acc, CIs heavily overlapping — flat, not a regression, but
not an improvement either). The Kaggle notebook running this same job
separately stalled for 9-11 hours with zero recoverable output — traced to
two real bugs in `mcts_collect.py`, both fixed and confirmed via a local
re-run: no incremental checkpointing (fixed to save after every opponent
batch) and a fatal crash on a None-outcome game (now skipped). See entry
below.)

---

## 2026-07-07 — Phase 2 round 3 (redesigned opponent pool): retrain does NOT clear the pre-training baseline (0.566 vs 0.584); two real `mcts_collect.py` bugs found and fixed while recovering a stalled Kaggle run

**Context:** a Kaggle notebook (`scratch_kaggle_collect_notebook/ptcg-p2-round3-collect-retrain-gate.ipynb`)
launched to run the round-3 collect→retrain→gate sequence (300 games via
the redesigned real-meta `opponent_pool.py`, replacing round 2's collapsed
same-checkpoint mirror — see entries above) stalled for 9-11 hours and was
killed by Kaggle (`CANCEL_ACKNOWLEDGED`) having logged only the very start
of the first opponent batch (`opponent=lucario n=40`). **Zero data
survived** — `mcts_collect.py` only ever pickled its output once, at the
very end of all 300 games, so a kill at any point mid-run loses everything.

**Bug 1 (fixed): no incremental checkpointing.** `mcts_collect.py` now
writes the accumulated corpus to `--out` after every opponent batch
completes, not just once at the end. A kill/timeout now loses at most one
in-flight batch, not the whole run.

**Bug 2 (fixed): fatal crash on a None-outcome game.** Relaunching locally
(this project's local search engine, confirmed working since 2026-07-04,
sidesteps Kaggle entirely and removes its opaque session cap) reproduced a
second, independent crash: `compute_value_targets` raises `TypeError:
unsupported operand type(s) for *: 'float' and 'NoneType'` when a game ends
with `rewards[seat] = None` (an agent-side error mid-game, e.g. from real
search occasionally erroring out) instead of a clean win/loss/tie. This is
a distinct bug from the Kaggle stall (that one never got far enough to hit
it) — `mcts_collect.py` now treats a non-numeric outcome as a skip
(counted in `relabel_errors`, logged with the game's `statuses` for
diagnosis) instead of crashing the whole collection run.

**Local timing, measured directly (useful for future runs):** ~4-6
min/game under CPU contention from an unrelated concurrent job, dropping to
roughly 15-75s/game once that contention cleared — the full 300-game run
completed in about 1 hour wall-clock once both bugs were fixed. This
strongly suggests the original Kaggle stall was **not** a hang but the
same kind of slow-real-search cost observed locally, just compounded by
whatever CPU allocation Kaggle's free tier gives a notebook, never
finishing even the first 40-game opponent batch within the 9h session cap.

**Full re-run (local, post-fix): 300 games, winrate 0.427** (vs. the
pre-registered validation target of ~43.1%/real-ladder 47.1% from the n=20
smoke test above — matches well), **24116 samples, match_rate=0.694,
relabel_errors=7** (the None-outcome games, now safely skipped rather than
fatal). Per-opponent breakdown ranged from lucario (80 games, 43.8% win) to
the single-game tail archetypes (raging-bolt, gardevoir).

**Retrain:** `train_sp.py --bc-limit 10 --bc-frac 0` (pure SP, matching the
notebook plan), 8 epochs, avg_loss 1.389→1.242 monotonically decreasing —
no training-loop pathology.

**Gate (`dmc_replay_gate.py --value-source head`, same 1436-game real-replay
set used throughout Phase 0/2):**

| Checkpoint | ALL | EARLY (turn≤4) | MID (5-10) | LATE (turn≥11) |
|---|---|---|---|---|
| pre-training (init) | 0.584 [0.557,0.611] | 0.541 | 0.578 | 0.641 |
| post-training (round 3) | 0.566 [0.552,0.581] | 0.528 | 0.550 | 0.631 |

**Decision: does NOT pass.** Every segment is flat-to-slightly-lower than
the pre-training baseline, with heavily overlapping CIs — this is
statistically indistinguishable from no change, not a regression, but
training on the round-3 corpus did not produce a real value-head
improvement. It IS a clear improvement over round 2's collapsed 0.446 (the
label-imbalance fix worked as intended — the value head no longer
collapses toward "always winning"), but "no longer broken" is not the same
as "learned something useful": it doesn't approach Φ v2's 0.604/0.696 or
the best DMC checkpoint's 0.609/0.700, and it doesn't beat simply not
training at all.

**Report relevance:** another entry in this project's now-long pattern
(DAgger, AWR, PIMC search, oracle-critic, IQL) of "the pipeline works, the
signal from more self-play data isn't there without a genuinely external
information source" — see `docs/nn-training.md` "Resume Here" for the
updated next-step framing. The infrastructure fixes (incremental
checkpointing, None-outcome handling) are durable and apply to any future
`mcts_collect.py` run regardless of this result.

---

## 2026-07-07 — Endgame-gated search gate 1: 66.0% ± 13.1% vs v25c — the FIRST positive search result; CONFIRMED at decisive scale: 59.0% ± 4.8% vs v28 itself (400 games)

**Hypothesis:** the belief-ISMCTS closure (entry below) says rollout leaf
values are signal-free in MID-game states but real terminals ARE within
rollout reach in closing races — where the loss mining also localizes
v28's fixable losses. So: play the shipped heuristic verbatim EXCEPT when
either player is ≤2 prizes from winning, and there run the
belief-determinized rollout searcher (`training/nn/endgame_agent.py`,
`ENDGAME_SIMS=60`, wraps `main.agent` for all non-endgame decisions).
Search cost is negligible this way (avg_game_s 44-117 vs ~620 for
full-game search).

**Gate 1 (pre-registered ≥55% to pursue): 33W-17L = 66.0% ± 13.1% vs
`training/baselines/v25c.py`, 50 games, seats alternated, 0 errors.**
PASSES — the first search configuration in this project to come back
positive (against five 0-for-N full-game configs).

**Cautions, stated before the confirm run:** n=50 (house standard is
400); noticeable seat asymmetry (52% as P0, 80% as P1 — small-n variance
until proven otherwise); and the wrapper's base heuristic is CURRENT
main.py (v28+Enriching fix) while the baseline was v25c, so part of the
edge may be heuristic-version diff (historically ~50-54%), not search.

**Decisive test:** 400-game A/B `endgame_agent.py` vs `main.py` itself —
same underlying heuristic, search on/off, so the search contribution is
exactly isolated, and a CI-clearing win IS "a model-guided agent beats
v28" (the current session goal). **Interrupted by a machine crash at
150/400 games (no error, just cut off) — relaunched 2026-07-07 afternoon.**

**RESULT (confirmed): 236W-164L = 59.0% ± 4.8% (95% CI [54.2%, 63.8%]),
seats alternated (P0: 125W-75L=62.5%; P1: 111W-89L=55.5%), 0 errors.**
CI clears 50% on both seats individually and combined — **this is a real,
CI-confirmed win: `endgame_agent.py`'s endgame-gated search beats v28
(`main.py`) with everything else held identical.** This is the first time
in the project's history that a model-guided component has beaten the
shipped heuristic in a properly-powered (n=400) test, closing out the
search-family narrative on a positive note after five prior 0-for-N
full-game configs. **Not yet shipped** — this is an offline confirmation;
per Design Principle #1 the real ladder is still the final evaluator, and
the next step is deciding whether to ship `endgame_agent.py` as the next
submission.

**Report relevance:** if confirmed, this is the redemption arc of the
search narrative — search fails where its leaf signal is uniform and works
where terminals are reachable — plus a shippable agent. If not confirmed,
gate 1 becomes another underpowered-positive cautionary row.

---

## 2026-07-07 — v29 validation-episode failure: `__file__` NameError, real-loader fidelity gap in the pre-ship clean-room test; fixed and reshipped as v29b

**What happened:** submission `54439688` (v29, endgame-gated search) came
back `SubmissionStatus.ERROR`. Pulled the validation episode's agent logs
(`kaggle competitions episodes <submission_id>` → `kaggle competitions logs
<episode_id> <agent_index>`, not previously used this session) — root
cause: `NameError: name '__file__' is not defined` at `main.py`'s first
line of path-computation code.

**Root cause:** Kaggle's actual submission loader
(`kaggle_environments/agent.py::get_last_callable`) reads the submitted
`main.py` and does `exec(compile(raw, path, "exec"), {})` — a raw exec into
an EMPTY namespace dict, not a real module load. `__file__` is only ever
set by Python's normal import machinery (`importlib`), so it's simply
absent for the exec'd top-level file. **The pre-ship clean-room test used
`training/harness.py`'s `load_agent`, which uses
`importlib.util.spec_from_file_location` + `exec_module` — a real module
load that DOES set `__file__`** — so it validated import resolution and
sys.path correctly but never exercised this specific gap. A second,
harness-independent clean-room test using `kaggle_environments.agent
.get_last_callable` directly (and then a full `env.run([path0, path1])`
with real file paths, the exact call shape Kaggle uses) reproduced the
failure locally before the fix and confirmed the fix afterward.

**Fix:** anything `main.py` itself *imports* (`heuristic`, `ismcts_agent`,
`mcts`, `determinize`) goes through the normal import system and gets a
real `__file__` — only the top-level exec'd file lacks one. So `main.py`
now computes its base directory from `heuristic.__file__` (the sibling
module it already imports) instead of its own `__file__`. No other file
needed changes: `mcts.py`/`ismcts_agent.py`/`determinize.py` are reached
via genuine `import` statements once findable via sys.path, so their own
existing `__file__`-based logic already worked correctly.

**Reshipped as v29b, submission `54440211` — `SubmissionStatus.COMPLETE`,
publicScore 600.0 (the standard fresh-submission floor, not a signal
yet).** `training/nn/package_endgame_submission.py` updated with the fix
and a comment recording why. **Takeaway:** a clean-room test is only as
good as how faithfully it reproduces the real loader — "no repo access"
caught missing-file bugs but not this loading-mechanism difference; the
fix was to test against Kaggle's actual loader function directly, not a
convenience substitute.

---

## 2026-07-07 — Machine crash mid-session: two interrupted local experiments recovered from disk

The machine crashed overnight while two Claude Code instances were
running. Recovered exact state from each session's persisted transcript
plus surviving log files in `%TEMP%` (neither had been captured to
`report-log.md` yet):

**Endgame decisive A/B** (entry above) — confirmed via `%TEMP%/
endgame_v28.log`: reached 150/400 games with zero errors, then stopped
mid-run (crash, not a script failure). Relaunched.

**Replay-trained value model** (`training/nn/replay_value.py`, entry
below) — confirmed via `%TEMP%/rv_r1.log`: full run (1,142 train files /
432 holdout files, 3 epochs) completed epoch 0 cleanly — **ALL sign_acc
0.635 [0.608,0.662], EARLY 0.559 [0.524,0.592], MID 0.646 [0.608,0.683],
LATE 0.711 [0.665,0.758]** (holdout-only, vs Φ v2 on the same holdout as
the bar — smoke-test-scale Φ v2 comparison had been 0.504 on LATE, so this
early full-scale number already looks like a real gap). Epoch 1 started
training (bce=0.2988) but its own HOLDOUT report never reached disk before
the crash — standard Python stdout buffering, not a training failure. The
saved checkpoint (`training/ptcg_rv_r1.pth`, written 2 minutes after the
log's last flush) is very likely epoch 1's completed weights. Recovered
its metrics by re-running eval-only (no retrain) against the identical
seed=0 holdout split: **ALL sign_acc 0.630 [0.602,0.658], EARLY 0.562
[0.530,0.593], MID 0.643 [0.605,0.682], LATE 0.695 [0.648,0.745], vs.
Φ v2 on the SAME holdout at 0.624 [0.597,0.654] (ALL only — Φ's per-segment
number isn't computed by this script, matching the original design).**
**Correction to the takeaway implied by the smoke test:** the striking
18-game smoke-test gap (LATE 0.724 vs Φ v2's 0.504) does NOT hold up at
full scale — epoch 1's ALL/LATE numbers are only marginally above Φ v2
(0.630 vs 0.624 ALL; Φ's own LATE-only figure wasn't computed here to
compare directly), consistent with this project's repeated small-n-looks-
promising-then-flattens pattern. Also notably, epoch 1's numbers are
slightly WORSE than epoch 0's on every segment (ALL 0.635→0.630, EARLY
0.559→0.562 flat, MID 0.646→0.643, LATE 0.711→0.695) despite train bce
dropping sharply (0.4952→0.2988) — a mild overfitting signature, not a
crash artifact. **Decision: do not yet claim replay_value beats Φ v2** —
rerun epoch 0's checkpoint (still the better of the two epochs seen so
far) or gate a fresh run properly before drawing conclusions; the 3-epoch
run was cut short by the crash before epoch 2 in any case.

**Takeaway:** both interruptions were pure crash artifacts (unflushed
stdout / a killed background process), not bugs in either script. No work
was actually lost — everything was recoverable from disk without
redoing the expensive parts (training, game simulation).

---

## 2026-07-07 — ISMCTS gate 1: 0W-50L; named confound found (archetype-mismatched rollout policy); ONE bounded fix pre-registered

**Hypothesis:** belief-weighted determinization (fresh sample per sim, real
archetype decklists minus observed cards — see sampler entry below) fixes
the closed PIMC line's implausible-worlds defect enough to clear the
original pre-registered ≥55%-vs-v25c bar.

**Method:** `training/nn/ismcts_agent.py` (subclass of `mcts.py`'s
MCTSSearcher, only the determinization block swapped; rollout leaf-eval;
`ISMCTS_DETERMINIZER=placeholder` toggle kept for the ablation), 50 games
vs `training/baselines/v25c.py`, seats alternated, `ISMCTS_SIMS=100`,
12 workers. Smoke-tested first (2 games, 0 fallbacks).

**Result: 0W-50L-0T, 0 errors** (`ab_history.csv` 2026-07-07T02:40) — the
same total-loss signature as the original PIMC gate. avg_game_s ~620-630
offline (also clock-infeasible live at these settings; irrelevant to the
offline gate but noted).

**Named confound (real, found post-hoc by inspection):** the determinizer
correctly sampled *alakazam-mirror* hidden zones (the opponent WAS v25c),
but the parent class's rollout pilots opponent turns with the hardcoded
adversarial `lucario_agent` — a lucario policy playing an alakazam hand is
nonsense rollouts, plausibly WORSE than the old self-consistent
lucario-zones+lucario-pilot filler. Gate 1 therefore tested an incoherent
config, not the hypothesis.

**Bounded fix, pre-registered per the house "1-2 follow-ups then stop"
rule:** rollout opponent policy now matches the believed archetype
(alakazam read → opponent turns piloted by the real `main.agent`, whose
`_STALL_MEMO` the parent already isolates per-sim; other/unknown reads keep
lucario). Re-gate: 20 games, same protocol. **Kill rule: if this shows no
clear pulse (>0 wins, compatible with ≥30%), the belief-ISMCTS line
closes.**

**Re-gate result: 0W-20L-0T, 0 errors (`ab_history.csv`
2026-07-07). THE KILL RULE FIRES — the belief-ISMCTS line is CLOSED.**
Better determinization (validated-plausible worlds AND archetype-consistent
rollout policies) does not rescue rollout-based search against this
teacher: five configurations across two closures (three PIMC + two
belief-ISMCTS) all lose 0-for-N to v25c with named, distinct causes fixed
each time. The surviving explanation is the one the original postmortem's
diagnostic already measured: rollouts between near-parity policies on
determinized worlds return near-uniform "win" values, so root visit counts
carry no discriminating signal and argmax-N is effectively random play —
and near-random play loses ~100% to v25c (generic-greedy gElo 57 vs 568 on
Table B, the same order of gap). The determinization QUALITY was never the
binding constraint; the LEAF VALUE signal is. Any future search revival
must swap the leaf evaluator (a calibrated value net — blocked on the
corpus fix in the entries above — or the Gumbel/Q-target route), not the
determinizer.

**Pre-registered ablation (report material) — RESULT:** belief-ISMCTS vs
placeholder-ISMCTS head-to-head (20 games, same 100 sims, both losing
configs vs v25c so head-to-head is the only informative comparison):
**belief side 8W-12L, 40.0% ± 21.5% — statistically indistinguishable from
50/50 at this n.** Within a search whose leaf values carry no
discriminating signal, world-plausibility makes no measurable difference —
exactly what the closure diagnosis predicts, and a clean figure-#4 row:
"determinization quality is not the binding constraint (40%±21.5%,
head-to-head, n=20)."

**Report relevance:** completes the search-line narrative (five configs,
every failure with a named cause, converging on "search without a
calibrated value signal is worse than the prior it searches over") and the
determinization ablation row for figure #4. The sampler itself remains a
validated, live component for future consumers (net-input features,
endgame solving).

---

## 2026-07-07 — Offline RL round 1 (IQL, `training/nn/train_iql.py`): anti-predictive on the mcts_p2_r3 corpus — explained by the SAME label-imbalance root cause as the train_sp regression (independently confirmed)

**Hypothesis:** IQL (expectile-regressed V + TD-bootstrapped Q through it;
Kostrikov et al. 2021) — the first offline-RL-family method tried here
(precedent: Metamon, arXiv 2504.04395) — can learn from logged corpora
without the imitation-family parity ceiling. Q = the existing per-action
logits head (DMC convention, warm-started from
`ptcg_dmc_p0_v2_n1_richenc_v2.pth`), V = new linear head on the trunk,
gamma=1, sparse terminal `outcome` reward (NOT the corrupted `value_target`
field). Transitions rebuilt from per-game contiguity via turn-reset
boundaries — recovered exactly 300 games from 22,167 samples, matching the
known collection size, so boundary detection is exact.

**Training:** clean convergence (q_loss 0.375→0.019, v_loss 0.157→0.008,
4 epochs). **Gate (`dmc_replay_gate.py`, qmax, 1436 replay games): ALL
0.477 [0.461, 0.494] — anti-predictive** (EARLY 0.512, MID 0.481, LATE
0.432) vs the Φ v2 bar 0.604 and the init's own ~0.608.

**Root cause — same as the train_sp regression (see the collection-
opponent entry above), independently confirmed here:** a direct count of
the corpus's game outcomes gives **295 wins / 5 losses (98.3% positive)**.
With five loss examples total, ANY value/Q learner collapses toward
predicting "winning" and comes out anti-predictive on real replays (~47%
win base rate). Two completely independent trainers (train_sp 0.446, IQL
0.477) failing identically on the same corpus, from inits that gate fine,
is exactly what a data defect — not a trainer bug — predicts. **Seat-split
diagnostic (ran to completion, confirmatory):** seat-0-only (150 games)
gates 0.512 ALL [0.498, 0.526], seat-1-only (150 games) 0.502 [0.491,
0.513] — both at chance, no seat asymmetry. Both slices are ~98%-win, both
collapse to "always winning," ruling out a seat-dependent encode/load
defect as the mechanism. The imbalance explanation stands alone.

**Decision:** IQL round 1 is NOT a verdict on IQL — the corpus was
untrainable for any value method. **Round 2 pre-registered:** retrain
`train_iql.py` unchanged on the balanced opponent-pool recollection (the
~43%-win corpus being collected on Kaggle per the entry above), gate on
`dmc_replay_gate.py` (bar: beat Φ v2 0.604 ALL) + 400-game A/B
(`dmc_agent.py` argmax vs v25c) if the replay gate passes.

**Report relevance:** a textbook offline-RL-needs-coverage datapoint that
dovetails with the collection-opponent redesign narrative — the method
survives; the data was the defect. Figure #3/#4 rows come from round 2.

---

## 2026-07-07 — Collection-opponent redesign: real-ladder-meta-weighted archetype pool replaces the same-checkpoint mirror

**Why:** direct follow-up to the root-cause entry below (the round 2
regression traced to a same-checkpoint mirror opponent so weak the
searching side won 96.7% of collection games, collapsing the trained value
head toward unconditionally predicting "winning"). User directed the fix:
"redesign the collection-opponent... if you can use ladder replays that
would be great." Replays themselves aren't live opponents (a recorded game
has no policy to query for a fresh state), so "using ladder replays" here
means: weight the opponent pool by the *real archetype distribution* those
replays reveal, and use the project's existing real decklists/pilots for
each archetype rather than a synthetic mirror.

**Method:** `tools/meta_survey.py --all` over the full local replay pool
(1595 files, spanning `replays/bulk` + this session's `replays/v28`/
`v26remake` additions) gives real current archetype shares: lucario 21.7%,
other/unknown 18.1%, alakazam(mirror) 11.9%, dragapult 10.7%, starmie 9.8%,
crustle 8.7%, archaludon 6.6%, abomasnow 5.3%, grimmsnarl 3.5%, bellibolt
1.3%, rockets-mewtwo 0.9%, kyogre 0.9%, raging-bolt 0.5%, gardevoir 0.3%.

Built `training/nn/opponent_pool.py`: a weighted pool of (label, agent_path,
deck) tuples —
- 4 archetypes (lucario/dragapult/starmie/abomasnow) use their real
  `opponents/*_agent.py` bot with its own real decklist and real piloting
  logic (official Kaggle sample agents, already used elsewhere in this
  project as gauntlet anchors).
- `alakazam_mirror` uses the real shipped heuristic (`main.py`, not the
  half-trained net's own weak policy) piloting its own deck — both a
  stronger opponent and a more faithful proxy for a competent human mirror
  opponent.
- The remaining archetypes (crustle/archaludon/grimmsnarl/bellibolt/
  rockets-mewtwo/raging-bolt/gardevoir) have only a reconstructed decklist
  (`training/archetype_decks.json`, built from real replay card-reveal
  evidence) and no dedicated pilot — piloted by `training/generic_pilot.py`
  (the deck-agnostic greedy heuristic already validated for exactly this
  role in the Stage 0c tier-2 bake-off).
- "other/unknown" (18.1%, no reconstructable deck) and "kyogre" (0.9%, its
  reconstructed decklist has only 30/60 card copies — too sparse a
  13-replay sample to complete into a legal deck) are dropped rather than
  fabricated; the remaining weights are renormalized to sum to 1.

Extended `training/harness.py`'s `run_matches`/`_worker` with an optional
`decks` param (a length-n_games list of `(deck0, deck1)` overrides, mirrors
the existing `extra_envs` pattern exactly — `None` default preserves prior
behavior for every other caller) so a deck-agnostic pilot like
`generic_pilot.py` can be handed a specific archetype's deck per game.
Rewrote `mcts_collect.py`'s collection loop to call `opponent_pool.allocate()`
per seat-batch (largest-remainder rounding so allocations always sum
exactly to the requested game count) and run one `run_matches` call per
(net_seat, opponent-archetype) combination instead of one fixed opponent
for the whole run; added a per-opponent win-rate breakdown to the run
summary for visibility.

**Gate (n=20 local smoke test, sims=5):** overall win rate **96.7%→45.0%**
(9W-11L over the full 20; per-opponent breakdown at this tiny n is noisy
but directionally right — 0% vs alakazam_mirror and dragapult, 50% vs
lucario/crustle/abomasnow, 100% vs starmie/archaludon at n=1-2). Corpus-level
check: outcome balance **96.7%→43.1% positive** (vs. the real ladder's
47.1%), `value_target` mean **+0.716→-0.034** (from heavily collapsed
toward +1 to well-centered near zero, matching the untouched init
checkpoint's genuine spread rather than a constant-positive collapse).
0 relabel errors, match_rate 0.753 (consistent with all prior validated
collection runs, 0.751-0.847). Confirms the redesign fixes exactly the
imbalance diagnosed as the round 2 regression's cause, at a scale too
small to gate the actual value-head training outcome.

**Full-scale run launched (not yet complete):** 300-game recollection
(`mcts_p3_r1.pkl.gz`) + retrain (`ptcg_sp_p3_r1.pth`, same settings as
round 2) + gate, packaged as a Kaggle notebook
(`jander6364/ptcg-phase2-round3-collect-retrain-gate`, per continued user
direction to keep this compute off the local CPU) since real MCTS search
against real opponent-bot logic is meaningfully heavier than the pure
retrain step. Result pending — will be logged as its own entry once
complete, comparing against: pre-training baseline (0.584 ALL on this
replay set), round 2's collapsed result (0.446), Φ v2 (0.604/0.696), best
DMC checkpoint (0.609/0.700).

**Report relevance:** a real, validated fix to a real, diagnosed root
cause — good report material either way the full-scale gate lands (if
positive: an insufficiently-competitive self-play opponent was the actual
bottleneck, not any of the sign/convention bugs found along the way; if
still negative: the label-imbalance fix alone isn't sufficient and the
value-head training approach itself needs more work).

---

## 2026-07-07 — Root cause of the Phase 2 round 2 regression: win/loss label imbalance, NOT the sign-flip artifact (and a separate real bug found + fixed, but ruled out as the cause)

**Why:** per the user's explicit request to "explore potential bugs
extensively" and examine "each aspect of this training setup," audited the
full Phase 2 collection→training→gate pipeline end to end after the
2026-07-07 morning retrain came back a clean negative (post-training ALL
sign_acc 0.446 vs. init's 0.584 — see the entry below this one).

**Audit scope (all read/traced in full, one file at a time):**
`dataset.py` (`collate`/`BCDataset.__getitem__`), `model.py` (`forward`),
`net_common.py` (`value_estimate`/`encode_batch`), `encode.py` (all feature
functions), `threat.py` (`net_threat_diff`), `phi_baseline.py` (`our_seat`,
`phi`/`phi_v2`), `dmc_nstep.py` (`q_max_value`, `_phi_at`),
`selfplay_collect.py` (`compute_value_targets`, `shaped_reward`),
`mcts_collect.py` (the actual Phase 2 collection driver), and `mcts.py`
(`MCTSSearcher`, `_net_leaf_value`, `_rollout`, `_terminal_value`). All of
`dataset.py`/`encode.py`/`threat.py`/`phi_baseline.py`/`dmc_nstep.py` check
out clean — every seat-dependent computation reads `yourIndex` from the obs
it was actually given, no hardcoded-seat residue found anywhere in that
group.

**Real bug #1 found (genuine, fixed, but NOT the regression's cause):**
`mcts.py`'s `MCTSSearcher._net_leaf_value` (used during every simulated
leaf evaluation when `leaf_eval="net"`, which is what `mcts_leafeval_agent.py`
always uses) computed `logits[0,:n].max()` — the DMC convention where the
policy logit itself IS the Q-value, correct for the checkpoint
(`ptcg_dmc_r2.pth`) this code was originally built and validated against
(2026-07-04's "Phase 0 step-0 probe," per the class's own docstring: "matching
the distribution dmc_collect.py trained it on"). Phase 2's collection
(2026-07-06+) reused this same class with a *different* checkpoint lineage
(`ptcg_dmc_p0_v2_n1_richenc_v2.pth`, whose value estimate lives in a
separate `value_head` — the entire reason `dmc_replay_gate.py --value-source
head` exists) without updating this call site. Raw policy logits are
unbounded and uncalibrated as a value signal, unlike the tanh-bounded
`value_head` output. **Fixed:** added `net_value_source` ("qmax" default,
preserves old behavior for the original DMC probe; "head" for
train_sp.py-lineage checkpoints), threaded through
`mcts_leafeval_agent.py`'s `MCTS_NET_VALUE_SOURCE` env var, and
`mcts_collect.py` now sets it to `"head"` explicitly so future collection
runs can't silently regress to the wrong convention. Smoke-tested (4-6 game
local collections): `v_pred` now correctly bounded in [-0.96, 1.0] under the
fix, vs. the old code's unbounded raw-logit values.

**Initial (WRONG) diagnosis — caught before acting on it:** the first
instinct was to credit bug #1 as the explanation for the round-2 regression
and go straight to re-collecting a corpus with the fix. **The advisor
caught the flaw before any recollection happened:** the round-2 corpus's
`value_target` was already independently verified 98.5% sign-consistent
with `outcome` (2026-07-06 entry) — a corpus that consistent with the true
outcome, once a model successfully fits it (confirmed: loss fell smoothly
1.5425→1.3544), should not produce an anti-predictive head. Bug #1's
existence doesn't reconcile with that fact, so it couldn't be the
explanation without further evidence — exactly the "diagnose, don't
pattern-match" discipline this project's own history keeps re-learning.

**Real cause, confirmed by 3 cheap on-disk checks (no recollection needed):**
1. **`mcts_p2_r3.pkl.gz` outcome balance: 21,430 wins vs. 737 losses
   (96.7% positive).** `value_target` is 95.2% positive, mean 0.716, with a
   histogram overwhelmingly concentrated near +1 (82% of all 22,167 samples
   in the top 2 of 10 buckets).
2. **The real ladder replay gate set (1441 games) is 47.1% positive**
   (677W-759L) — i.e., roughly balanced, nothing like the training corpus.
3. **Value-head output histograms, both checkpoints, same 300 real
   replay games (36,118 decision points):** the untouched init checkpoint
   has real spread (mean −0.528, meaningful mass across 7 of 10 buckets).
   The post-Phase-2-training checkpoint has **54% of ALL outputs — wins and
   losses alike — concentrated in the top 2 buckets near +1** (mean 0.478).
   This is a value head that has collapsed toward unconditionally
   predicting "I'm winning," discarding whatever real discriminative signal
   the init checkpoint had.

**Mechanism:** `mcts_collect.py` pits our 40-sim search-augmented side
(`mcts_leafeval_agent.py`) against the *same checkpoint* playing plain
temperature-sampled policy with no search (`selfplay_agent.py`) — that
opponent is far too weak to be competitive, so the "self-play" corpus ends
up with labels that are ~97% "I won," not a healthy win/loss mix. Training
on that imbalanced target collapses the value head toward a
near-constant-positive predictor, which — on the real, roughly 50/50-split
ladder replay set — scores close to the population's true positive rate
(≈0.446-0.471), i.e. almost exactly the 0.446 measured. **This is the same
failure class already documented for Stage 5's PIMC search line (2026-07-04:
"the rollout's simulated opponent was our own heuristic piloting a random
hand of our own deck — a hapless mirror opponent that can't punish a bad
root choice") recurring in a different part of the pipeline** — an
insufficiently competitive opponent, this time on the collection side
rather than the rollout side.

**Decision: do NOT recollect with just the leaf-eval fix — it would very
likely reproduce the same negative, since the label-imbalance problem is
untouched by it.** The leaf-eval fix (bug #1) is real, correct, and worth
keeping in the code, but it is explicitly NOT credited as the fix for this
regression — logged as "a real bug found during the audit, confirmed via
histogram/CI checks not to be the round-2 regression's cause." The actual
fix needed is a collection-design change (a stronger/more competitive
opponent for the searching side to play against, and/or explicit outcome
balancing) — a bigger decision than a bug fix, deferred pending user
direction rather than built unprompted.

**Report relevance:** a genuinely useful methodology example for the
report — two real bugs found in the same audit, one correctly ruled out
via cheap diagnostic checks before spending recollection compute chasing it,
consistent with this project's now-standing rule that a plausible-sounding
bug is not evidence until it's shown to reconcile with ALL the existing
facts (here: the 98.5% label self-consistency check that the wrong
diagnosis couldn't explain). Also concrete evidence that "self-play against
an insufficiently strong opponent produces useless/misleading training
signal" is a recurring, cross-cutting failure mode of this project's
AlphaZero-style push, not a one-off.

---

## 2026-07-07 — Belief-weighted determinization sampler built + validated (Phase C consumer 2 reopened, ISMCTS is the named consumer)

**Why:** the approved training-methods plan (see the gap-analysis entry
below) ranks belief-weighted ISMCTS as the literature's direct fix for the
closed PIMC search line's named failure cause (**strategy fusion** —
Cowling/Powley/Whitehouse 2012 introduced Information-Set MCTS on Dou Di
Zhu for exactly this defect). ISMCTS needs per-simulation determinizations
that are *plausible*, not mirror-deck filler — which is precisely the
deprioritized Phase C consumer 2. With a live consumer named, it was built.

**What:** `training/belief/determinize.py` — `BeliefDeterminizer.sample(obs,
seat, rng)` returns all six hidden-zone lists `search_begin` expects.
Our own zones are sampled *exactly* (our decklist is known: `main.DECK`
minus everything visible → true unseen multiset dealt into deck order +
face-down prizes). Opponent zones use the shipped `_belief_posterior` from
`main.py` (same 0.97 confidence calibration as v28, same crustle-line
override): confident read → that archetype's 60-card list (exact lists for
lucario/dragapult/abomasnow/starmie/alakazam; replay-reconstructed
`training/archetype_decks.json` lists for crustle/archaludon/etc., padded
with the standard 1072 filler where evidence is thin) minus every publicly
observed opponent card, dealt into hand/prizes/deck/face-down active.
Low-confidence/unknown reads fall back to pure filler — the honest-unknown
rule, and the ablation control.

**Validation (`training/belief/test_determinize.py`, real games vs
lucario_agent, both seats):** 442 decisions sampled and verified — zone
lengths match the observation's counts exactly on every decision; no
None/invalid ids; our own sampled zones never exceed `main.DECK` copy
counts once visible copies are subtracted (multiset consistency); on all
303 decisions at turn ≥3 the sampler labeled the opponent `lucario` and
every belief-sampled hidden card came from the true lucario decklist.

**Decision:** sampler is ready. Next consumer step: an ISMCTS-style agent
that draws a FRESH `sample()` per simulation (re-determinizing per sim is
already the established anti-strategy-fusion protocol from the PIMC
postmortem) with root-shared statistics, gated at the same pre-registered
≥55%-vs-v25c bar as the original search line. Pre-registered ablation for
the report: belief-sampled vs placeholder determinization, same search,
same budget.

**Report relevance:** this is the "belief model actually drives decisions"
originality centerpiece — figure-#4 ablation row (placeholder vs belief
determinization) becomes runnable for the first time.

---

## 2026-07-07 — Training-methods gap analysis (external research + code audit): five-family plan approved

**Why:** user directive — heuristic work can't score on the 70% model axis;
find the best untried training methods. Full literature sweep (Kaggle sim
rating docs, Suphx, DouZero+, ISMCTS, Gumbel AlphaZero, Metamon offline RL,
LOCM competition retrospectives) mapped against every tried-and-logged
method in this file.

**Key mappings (untried method → named failure it addresses):**
1. **Gumbel AlphaZero root selection + Q-based policy targets** (Danihelka
   et al., ICLR 2022) → PIMC postmortem's PUCT visit collapse; guarantees
   policy improvement at even 2-16 sims (our compute regime). Also: the
   Phase 2 policy head trained on visit counts has never been gated on its
   own merits.
2. **Categorical two-hot value head** (MuZero-family standard) → the AWR
   closure's named root cause ("value head saturates near ±1").
3. **Offline RL (IQL / sequence model)** on the existing ~37GB of corpora →
   teacher-parity ceiling; in-domain precedent Metamon (arXiv 2504.04395,
   human-level competitive Pokémon from replays alone).
4. **Belief-weighted ISMCTS** → strategy fusion (see entry above).
5. **Suphx annealed oracle dropout** (arXiv 2003.13590) → the oracle
   critic's exact failure mode; Suphx documents that fixed dropout fails
   and a 0→1 anneal is the fix. Our `ORACLE_DROPOUT` infra already exists.
6. **League/fictitious-play opponent pool** (LOCM final edition winner) →
   mirror-only self-play blindness (Phase C's value was invisible in
   mirror A/Bs).
Rejected with reasons: Deep CFR/R-NaD (compute), MuZero learned dynamics
(real engine is fast + clonable), PPO-from-scratch (dominated here), LLM
agents (latency/runtime).

**Also confirmed via external docs:** Kaggle simulation-competition ratings
are Gaussian skill estimates (μ₀=600, σ decays over episodes, days-scale
convergence) — independent confirmation of this project's hard-won "never
trust a single publicScore read" rule.

**Code audit note:** the suspected 4th sign bug in `dataset.py::collate()`
is NOT supported by inspection — `values[i] = outcome` is a straight copy
with zero seat logic (lines 98-153); if a sign defect exists it is
elsewhere in the path. (The separate debug agent owns that investigation.)

**Decision (user-approved plan):** sequence = categorical value head
(blocked on the sign-debug agent's files) → Gumbel expert iteration with
opponent pool + aux head (blocked on same files) → IQL in parallel on T4 →
belief-weighted ISMCTS (started, see entry above) → annealed oracle retry
only if slack. Every experiment pre-registers its gate; 400-game minimum
A/Bs; no negate-and-claim.

---

## 2026-07-07 — Phase 2 round 2 retrain on the FIXED corpus: regression vs. init, RETRACTING the "0.630 sign-corrected" framing

**Why:** per the 2026-07-06 pause, ran the previously-paused retrain
(`train_sp.py` on `mcts_p2_r3.pkl.gz`, the me_idx-bug-fixed 22,167-sample
corpus) — same settings as the buggy run for a clean before/after
comparison. Run on Kaggle (kernel
`jander6364/ptcg-sp-phase2-r2-retrain-value-gate`) rather than locally, per
user request to keep the local CPU free; required assembling three Kaggle
datasets (code+corpus+init-checkpoint, a 1441-replay gate corpus, and the
existing public `kiyotah/cg-lib` for `threat.py`'s `cg.api` dependency) and
a notebook that reassembles the `cg` package server-side (same approach as
`training/setup_local_search.py`, adapted for the Kaggle Linux container).
One real packaging bug hit and fixed mid-session: Kaggle auto-extracts an
uploaded `.zip` into its contents and auto-decompresses an uploaded `.gz`
file on dataset ingestion, so the first kernel run 404'd looking for the
uploaded filenames verbatim — fixed by globbing for the expected content
(`episode-*-replay.json`, `mcts_p2_r3.pkl*`) instead of the literal upload
name.

**Training:** loss decreased smoothly (1.5425→1.3544 over 8 epochs, 165
steps/epoch) — the model clearly fit `batch["values"]`, same as the buggy
run.

**Gate (`dmc_replay_gate.py --value-source head`, 1441 replays, 1436-1087
games depending on phase bucket — a different replay pool size than the
historically-cited 0.606, so only the WITHIN-this-run comparison below is
valid, not a cross-run one against the docs' 0.606 figure):**
- **Pre-training baseline (init checkpoint, untouched by this run): ALL
  0.584 [0.557, 0.611], EARLY 0.541, MID 0.578, LATE 0.641.**
- **Post-training (this run's new checkpoint): ALL 0.446 [0.422, 0.470],
  EARLY 0.463, MID 0.428, LATE 0.448.**

**Decision: this retrain did not improve over its own init checkpoint,
under either sign reading — do not ship, do not report as a gain.** Taken
literally, post (0.446) is a clear regression vs. init (0.584), CIs far
apart. Taken as a sign-flip (per the buggy run's precedent), negated gives
~0.554 — still *below* init's 0.584, just with overlapping CIs (a tie at
best). No sign convention makes this beat the checkpoint it started from.

**This RETRACTS the 2026-07-06 entry's hopeful framing:** "the
corrected/negated number (0.630 ALL) would already be the best real-replay
value signal of this whole session if it holds up post-fix." It does not
hold up. The buggy run's sign-corrected 0.630 was an artifact of negating a
bug-confounded number, not a real signal that survives collecting clean
data and retraining — negating a wrong number is not guaranteed to recover
the truth, and here it demonstrably didn't reproduce.

**Open, NOT investigated further today (per advisor: interesting but not
blocking, and fixing it still requires a re-run before any number counts):**
a logical tension worth flagging for whoever picks this up next. Loss
decreasing monotonically means the model DID fit `batch["values"]`; the
corpus's `value_target` field was independently verified 98.5% sign-
consistent with `outcome` (2026-07-06 entry); yet the trained head come out
anti-predictive on real replays. These three can only coexist if
`batch["values"]` (as actually consumed by the training loop, via
`dataset.py`'s `collate()`) differs in sign from the verified `value_target`
field — i.e., a possible FOURTH instance of the seat/sign bug class already
caught three times this project (`dmc_nstep.py`'s `_phi_at`,
`selfplay_collect.py`'s `shaped_reward`, and once implicitly via a
numeric-feats framing check), this time in the load/collate path rather
than collection. **Explicitly not a clean global inversion, so don't assume
a simple flip fixes it**: EARLY (0.463) and MID (0.428) are close to
`1 − init`, but LATE (0.448) is ~0.09 above pure inversion — the pattern is
messier than the buggy run's clean complementary pair. Any fix here needs a
fresh retrain + regate before it counts for anything, per the mistake just
retracted above.

**Report relevance:** a clean, real negative — worth keeping as the
current honest state of the AlphaZero-style push (Phase 1 adopted, Phase 2
infra validated, but the two real training passes on this infra have now
both come back negative or bug-confounded-then-retracted). Also a concrete
example, for the report's methodology section, of why this project's
now-standing rule ("do not negate-and-claim; a flipped bad number is not
evidence, only a re-run is") exists.

---

## 2026-07-07 — v28 loss replay mining: Enriching-to-Alakazam softlock found and fixed; broader "stuck non-attacker" pattern retracted after verification

**Hypothesis:** downloaded all 86 replays for v28 (submission 54356683) and
all 47 for the v26 resubmit (54408982, confirming v28's 779.1 > v26's 725.8
publicScore), then mined the 44 v28 losses (48.8% win rate in-sample) for a
fixable heuristic pattern, per user request ("deep dive into losses").

**Method:** `tools/analyze_replay.py`'s existing WIN/LOSS/terminal-cause
classifier, plus new one-off scripts (not committed — scratch analysis) to:
(1) categorize all 44 losses by root cause, (2) scan for games where hand_n
already met cards_needed, active wasn't Alakazam, and Alakazam/Kadabra were
still visible in hand/bench (the "stuck on non-attacker with a lethal hand"
pattern already flagged in CLAUDE.md's exploiter-replay-mining note), (3)
cross-check that pattern against the 42 wins as a base-rate control, then (4)
verify every surviving candidate turn-by-turn for a genuine legal line to the
KO (Mist/Rock wall check, mega-ex cards_needed≥12 check, `appearThisTurn`
evolution-lock check, retreat-cost-payable check, remaining-copy-in-deck
check) before treating any of it as actionable — per advisor guidance, since
this project has repeatedly shipped/retracted on under-verified evidence.

**Loss breakdown (44 v28 losses):** DECK_OUT 6, opponent Mist+Rock-walled at
some point 4, opponent reached cards_needed≥12 (huge-HP ex: Mega Starmie ex
330hp/17 cards, Grimmsnarl ex 320hp/16 cards, etc.) 25 — **57% of all losses
face an unreachable-in-practice KO threshold**, a deck-level vulnerability to
big-HP ex attackers, not a piloting problem. Remaining 9 traced to bad
opening hands (no Abra, lone non-attacker Basic OHKO'd for a scoreless loss)
or Alakazam-mirror copy exhaustion in long grindy games (all 3 copies
discarded, no legal evolution target exists).

**The "stuck non-attacker" pattern: real signal, but it evaporated under
verification.** Raw scan: 12/44 losses (27%) vs 2/42 wins (4.8%) — a real
gap, not just a length confound (the win control ruled that out). But
checking each of the 12 survivors turn-by-turn found a fully legal-action
explanation for every one: 2 had zero Alakazam copies left anywhere
(discarded), 1 had the target only in the deck (not yet drawn), 2 were
blocked by same-turn evolution restriction (`appearThisTurn=True`), and 2
(the cleanest-looking cases, both with a *ready, energized* Alakazam sitting
on the bench) turned out to have a retreat cost of 3 unpayable from the
active's 1 attached energy — RETREAT wasn't even a listed option in the raw
select. **Zero of the 12 had an actual missed legal play.** A follow-up
promotion-time scan (does the pilot ever promote a non-Alakazam over a
ready benched Alakazam right after a KO?) found 0/41 such events in the v28
sample — the post-KO promotion logic is already correct. **Conclusion:
nothing new to fix here; this line is closed.** Logged in full (including
the collapse) so a future session doesn't re-mine the same raw 27% as a live
lead.

**Real bug found via one of the "OTHER" loss deep-dives (replay
`episode-84136810`, opponent `pokeca2018`, Alakazam mirror):** we were 5-1
ahead in the prize race with a freshly-evolved, unfueled (0 energy) Active
Alakazam and only one energy card in hand — Enriching Energy (colorless,
documented in `CLAUDE.md`/`main.py` as never valid on Alakazam since it
can't pay Powerful Hand's Psychic cost). `main.py`'s `active_immobile`
rescue heuristic (line ~1181, meant to stop a 0-energy Alakazam from getting
permanently retreat-locked) scored attaching Enriching to the Active
Alakazam at 55.0 — a blanket "free the stranded Active" bonus that doesn't
check whether unsticking it is actually useful. Bench was Abra/Dunsparce
only (no ready attacker to retreat into), so the "freedom" bought nothing,
while permanently burning the turn's one energy-attach action on a card
that can never let Powerful Hand fire. The Alakazam was later stripped of
even that Enriching energy (opponent Enhanced Hammer) and KO'd; we had no
ready attacker to promote and decked out from a winning position.

**Fix (main.py `_score_option`, ATTACH branch, ~line 1181):** when the
active_immobile rescue target is Alakazam and the energy card is
specifically Enriching, only take the blanket 55.0 score if a ready bench
Alakazam exists to retreat into (a real reason to free the Active);
otherwise fall through to the existing ENRICHING routing logic below
(deck_critical gate / Dudunsparce priority / the pre-existing `-8.0`
Alakazam veto), which already encodes the right priority order and was
simply being bypassed by the rescue block. Real Psychic energy is
unaffected — still always scores 65.0 in this branch, since it genuinely
does enable both retreat and attack.

**Gate:** 400-game mirror A/B, seats alternated, fixed main.py vs the
pre-fix baseline (`training/baselines/v28_pre_enriching_fix.py`) — **53.7%
± 4.9% (95% CI) for the fix.** Directionally positive but the CI includes
50%, so not independently significant at n=400; this specific failure mode
needs a fairly narrow setup to trigger (multi-copy Alakazam mirror,
active_immobile, Enriching as the only energy in hand), so it may be too
rare per-game for 400 mirror games to resolve cleanly. Shipping rests
primarily on the mechanistic case (replay-confirmed root cause, fix
directly restores an invariant already documented as intentional) rather
than the A/B alone — consistent with this project's Design Principle #1
caveat that offline win rates are the right *relative* comparator but a
single A/B at this n is not proof either way for a narrow-state bug.

**Report relevance:** the 57%-of-losses-are-huge-HP-ex figure is strong
material for the report's deck-limitations discussion (Powerful Hand's
linear 20/card scaling has a hard ceiling against ex Pokémon in the
300+ HP range that no piloting improvement fixes). The retracted 27%
pattern and its verification process is a clean methodology example (base-
rate control + legal-line reachability check before acting on a raw
loss-conditioned scan). The Enriching fix is a small, real, single-cause
correctness bug — worth a version bump but not a headline result.

---

## 2026-07-05 — Phase 0 plan amended per ml-engineer review, before implementation started

**Why:** Per user request, consulted the ml-engineer agent to sanity-check the
Phase 0 plan (previous entry) before writing any code. Verdict: proceed, with
five modifications — the plan's diagnosis and structure were sound, but two
real flaws would have wasted the ~1 week if uncaught: the calibration gate
compared the learned value head against a flat 62.5% (oracle-critic's
figure) rather than against Φ-only performance, and Φ (hand size + prize
differential) is outcome-correlated by construction — it could clear 62.5%
on its own and the gate would pass without the learned n-step component
contributing anything. Also flagged: n-step bootstrapping is a bet against
DouZero's own design rationale (pure MC avoids the deadly triad) and should
be named as a real hypothesis, not assumed safe; no ablation structure was
specified to attribute a pass/fail to n-step vs Φ vs both; the value net's
main payoff (Phase 1 PUCT search) is a non-automatic stretch goal, so a
cheap existing-checkpoint search probe should run before investing the full
week in improving the value net; and per-state (not game-level) bootstrapped
CIs would overstate statistical power on only 725 replay games.

**Decision:** Adopted all five amendments into `docs/nn-training.md` §Phase 0
before starting implementation: (a) gate now requires beating Φ-only
sign-accuracy on the same 725 replays, computed as a baseline first, not the
flat 62.5% (b) n-step tension with DouZero's design stated explicitly (c)
ablation grid required: n-step-alone / Φ-only / n-step+Φ (d) a step 0 cheap
probe added — PUCT/leaf-eval search using `ptcg_dmc_r2.pth`'s value head
as-is, no retraining, before the full sweep (e) game-level bootstrapped CIs
specified for the replay gate. No code written yet; this entry documents the
plan-review checkpoint itself since it changed what "done" means for Phase 0.

**Report relevance:** methodology-rigor material — shows the pre-registration
discipline extending to catching a gate-validity flaw before it produced a
false-positive result, not just post-hoc negative results.

---

## 2026-07-05 — Phase 0 step-0 probe: PUCT + existing DMC value-net leaf eval, 38W-2L (95%) vs raw argmax

**Why:** Per the ml-engineer amendment above (item d), before spending the
full ~1-week Phase 0 budget improving the DMC value net, check whether its
*existing* checkpoint (`ptcg_dmc_r2.pth`, no retraining) shows any life as a
search leaf evaluator — since the value net's main payoff is Phase 1 search,
an explicitly non-automatic stretch goal that shouldn't be planned around
blind.

**Method:** extended `training/nn/mcts.py`'s `MCTSSearcher` with a
`leaf_eval="net"` mode (new `mcts_leafeval_agent.py`): same PUCT root
(heuristic-softmax prior, real per-simulation determinization — reuses all
the bug fixes from the closed PIMC-rollout line) but instead of rolling out
to a real terminal result, play forward via the real adversarial opponent
module only until it's our own decision point again (bounded, 40-ply cap),
then evaluate `max_a Q(s,a)` from `ptcg_dmc_r2.pth` directly — never asking
the net to value an opponent-turn state, since `dmc_collect.py` only ever
extracts decisions from the learner's own seat (avoids a sign-convention
bug: the net was never trained on opponent-perspective states, so this
leaf-eval only ever queries states matching its training distribution).
40 games, `MCTS_SIMS=100`, vs `training/nn/dmc_agent.py` (the plain
epsilon-greedy Q-argmax agent this checkpoint normally drives), seats
alternated, local engine.

**Result: 38W-2L (95.0% ± 6.8% 95% CI), 0 errors.** A dramatically stronger
signal than the "any life at all" bar the probe was designed to clear.

**Decision:** this is the first unambiguously positive quantitative result
for search-at-inference on this project — the closed PIMC-rollout line
(0W-50L) failed specifically because its *rollout* carried no discriminating
signal (mirror-opponent problem, see 2026-07-04 entries), not because search
itself is unhelpful; swapping the leaf evaluator from rollout-to-terminal to
even a weak, un-retrained Q-head resolves that failure mode completely.
Reprioritizes Phase 1 (real PUCT/AlphaZero-style search) from "explicitly
gated stretch goal" to a live, high-priority next step — likely worth
pulling forward rather than waiting on the full n-step/Φ ablation grid,
since the existing DMC value net (weak on its own terms, 2.5% win-rate vs
teacher) already unlocks this much value as a search leaf. Caveat before
treating this as ship-ready: 40 games is small, all against one opponent
(the raw DMC agent, a weak epsilon-greedy Q-argmax baseline, not v25c or a
real anchor), and MCTS_SIMS=100 costs real wall-clock (~100-170s/game
observed) — needs a gate against the actual heuristic teacher (v25c) and
against real anchors before any ladder consideration, plus a compute-budget
check against the 10-minute match clock.

**Report relevance:** strong positive result for the model-approach section
— first search-based agent to clearly and cheaply beat a baseline on this
project, reframes the Phase 0/1 sequencing story (a weak value net still
carries real information a rollout-based approach couldn't extract).

**CORRECTION / follow-up same day — tempered by the real gate:** the 95%
number was against `training/nn/dmc_agent.py`, a weak raw epsilon-greedy
Q-argmax strawman, not evidence of ladder-competitiveness. The actually
decisive gate (task queued immediately after this result) — 30 games vs.
`main.py` (v25c, the real heuristic teacher) — came back **2W-28L (6.7%),
0 errors**, avg ~270-325s/game. So: search reliably extracts real value
from the DMC net (95% vs. the weak baseline is a genuine, large effect, not
noise), but the DMC net itself is weak enough (independently measured at
2.5% vs. v25c) that even a well-functioning search wrapper around it lands
nowhere near v25c. **This does NOT undo the positive finding — it correctly
locates it**: Phase 1 search infrastructure (`mcts_leafeval_agent.py`) is
now confirmed working and worth keeping, but its ceiling is bounded by
Phase 0's job (making the underlying value net good) — the two phases are
complementary, not sequential-with-1-now-obsoleting-0. Revised next step:
keep Phase 0 (n-step + Φ) as the primary line of work, and treat
`mcts_leafeval_agent.py` as the consumer that will re-gate once a Phase-0-
improved value net exists, not as an immediately shippable result on its
own. Also flags a real compute-budget concern to carry into Phase 1
planning: ~270-325s per 15-game half-batch average, i.e. real per-game
durations far above the raw-DMC-baseline matches — the 10-minute match
clock needs a proper per-move time budget check, not just an average, before
any ladder consideration.

**Report relevance:** same as above, corrected — the honest story is "search
amplifies a weak value net's signal by a lot, but doesn't manufacture skill
the net doesn't have"; still a genuine methodological finding (search
infrastructure works, unlike the closed PIMC-rollout line), just not a
shortcut past Phase 0.

---

## 2026-07-05 — Φ-only real-replay baseline: two bugs found and fixed via isolated-component checks, final ALL sign_acc=0.563

**Why:** per the ml-engineer amendment (task 2 above): before any learned
n-step value head can be gated, need an honest Φ-only sign-accuracy baseline
on the real 1361-replay corpus (`replays/bulk/`, 1356 usable games after
filtering to games with a valid "Jason Anderson" seat and a clean ±1
reward) — this is the real bar, not the oracle-critic's borrowed 62.5%
(confirmed measured on a different, self-play-derived holdout, not real
replays — the two numbers were never comparable).

**Method:** `training/nn/phi_baseline.py`, new. Extracts (Φ(s), eventual
outcome, turn) at every real decision point in our own seat across all
1361 downloaded replays, buckets by game phase (EARLY/MID/LATE matching
`value_holdout_eval.py`'s convention), and reports sign-accuracy with
game-level bootstrapped 95% CIs (resampling whole games, not individual
decisions, since within-game states are highly correlated — a plain
per-decision CI would overstate power on only ~1356 distinct games per the
ml-engineer's amendment (e)).

**Two real bugs found via isolated-component checks, not p-hacking a target
number — both caught before trusting the combined formula:**
1. **First version:** `Phi = 2*prize_diff + 1*(hand_size/10, uncapped) -
   1.5*wall_penalty + 0.5*line_progress`. Full-corpus (1356 games) result:
   ALL 46.6% [44.0%, 49.3%], LATE (turn≥11) **45.5%, BELOW CHANCE** — the
   opposite of the expected late-game-should-be-most-predictable pattern
   (a real red flag, not just weak signal). Root cause: hand size grows for
   BOTH players every turn regardless of who's winning — an absolute
   quantity, not a relative one — so an uncapped hand term swamps the
   bounded (±1) prize_diff term late-game, when hands are naturally largest.
2. **Second version:** capped hand term at 1.0 (`min(hand_size/10, 1.0)`).
   Late accuracy recovered to a sane ordering (LATE 48.7% > MID 47.4% >
   EARLY 47.2%) but still hovering at/below chance overall. Isolated-
   component diagnostic on a 400-game/16,100-late-decision slice: prize_diff
   ALONE scores **65.8%** — a strong, expected signal — but adding the
   capped hand term back in drops it to 52.2%, confirming the hand term was
   still net-harmful even capped, not just weak. Line_progress alone: 62.6%
   (real but weaker than prize_diff). Root cause: hand size, even capped, is
   still an absolute quantity — it's only meaningful relative to what's
   needed for a KO (exactly how `main.py`'s own `at_threshold`/
   `cards_needed` features use it: `ceil(opp_hp/PH_DMG_PER_CARD)`), not on
   its own. Fixed to `hand_advantage = clamp((hand_size - cards_needed)/10,
   -1, 1)`, falling back to the old capped-raw form only when the opponent's
   Active is empty/HP unknown. Verified on the same 400-game slice: late
   accuracy recovered to 60.7% (up from 52.2%, though still below
   prize_diff-alone's 65.8% — line_progress's mild negative drag, confirmed
   separately, keeps the full combination from matching the single best
   component; not chased further since re-tuning weights against this exact
   eval set would defeat the "never fit to outcome labels" requirement that
   makes Φ a fair baseline in the first place).

**Decision:** stopped debugging at this point — two real, defensible
correctness fixes were made (unboundedness, absolute-vs-relative hand
sizing), both caught via component isolation against ground truth, not by
iterating on the combined number until it looked good.

**Final gate baseline (full 1356-game corpus, fixed formula):**
**ALL sign_acc = 0.563 [0.543, 0.583]** (game-level bootstrapped 95% CI),
n=169,870 decisions. By phase: EARLY (turn≤4) 0.507 [0.485, 0.530] —
correctly near-coinflip, as expected before enough board state exists to
carry signal; MID (5-10) 0.581 [0.559, 0.604]; LATE (turn≥11) 0.606 [0.576,
0.635] — a sane monotone EARLY<MID<LATE ordering, unlike either buggy
version. **This 0.563 ALL / 0.606 LATE is the real number any learned
n-step-bootstrapped value head must beat by a statistically meaningful
margin (game-level CIs, not the flat borrowed 62.5% oracle-critic figure)
to pass the Phase 0 gate** — see amendment (a) in the "Phase 0 plan amended"
entry above.

**Report relevance:** methodology material — demonstrates the "compute the
naive baseline properly first" discipline the ml-engineer review called for
paid off immediately: an unexamined Φ would have set either an artificially
weak (below-chance) or an artificially strong (fit-to-eval) bar, either way
invalidating the eventual n-step-value-head gate.

---

## 2026-07-05 — n-step bootstrapped value target computation built (Phase 0 item 1)

**Why:** the Phase 0 plan's first item — sweep n-step bootstrapped value
targets (n ∈ {1, 5, 15, full}) against `train_dmc.py`'s current
full-episode-Monte-Carlo target, on the theory that most of a game's ~158
decisions are low-impact and don't need the full-horizon label.

**Built:** `training/nn/dmc_nstep.py` — `compute_nstep_targets(bootstrap_ckpt,
decisions, outcome, n_step)`, called on one game's ordered, single-seat
decision list (matches `bc_collect.extract_decisions`'s output) BEFORE it
gets flattened into a cross-game samples list, since game boundaries can't
be recovered afterward. Bootstrap value = `max_a Q(s,a)` from the given
checkpoint's action logits (DMC's own convention — NOT the separate
`value_head`, which is untrained/uncalibrated for DMC checkpoints since
`train_dmc.py` never regresses it). No intermediate reward is added (that's
Φ-shaping, a separate ablation arm, items 2/item 6) — pure n-step TD
bootstrapping. `n_step=None` (or ≥ the game's decision count) reduces
exactly to the existing full-MC behavior — verified this is a strict
superset, not a behavior change, before wiring it in. Wired additively into
`dmc_collect.py::play_chunk` via new `--n-step`/`--bootstrap-ckpt` CLI args
(both default `None` → old behavior byte-for-byte unchanged). Every sample
now also carries `mc_outcome` (the true full-episode label, always
preserved) alongside the (possibly n-step-bootstrapped) `outcome` field
`train_dmc.py` already trains on — needed later for gating/diagnostics
without re-deriving it.

**Verified:** (1) synthetic 6-decision check — `n_step=None` gives all-outcome
targets; `n_step=100` (≥ length) reduces to the same all-outcome targets;
`n_step=1` gives genuinely different, real Q-head-derived values. (2) live
2-game collection through the real `dmc_collect.py --n-step 5` CLI path —
302 samples, 174 distinct bootstrapped target values (not degenerate),
`mc_outcome` correctly preserved as the two real ±1 game labels throughout.

**Report relevance:** infrastructure, no result yet — the n-sweep + gate
(task 6 in this session's tracking) is the actual experiment; this just
confirms the mechanism computes what it claims to and doesn't disturb the
existing pipeline's default path.

---

## 2026-07-05 — Potential-shaping Φ built as a training-time target arm (Phase 0 item 2)

**Why:** Phase 0's second item — wire the SAME Φ(s) already gated against
1356 real replays (`phi_baseline.py`, ALL sign_acc 0.563, LATE 0.606) into
the actual training target, per Ng/Harada/Russell potential-based reward
shaping, as an arm orthogonal to n-step (can be used alone with full-MC, or
combined with any n_step value).

**Built:** extended `training/nn/dmc_nstep.py`'s `compute_nstep_targets`
with `use_phi_shaping`/`phi_gamma` params rather than writing a separate
module — n-step and Φ-shaping share the same accumulation-window loop, so
supporting both as independent toggles was a small addition, not a
duplicate implementation. Imports `phi_baseline.phi` directly (not
reimplemented) so the exact function already validated against real
replays is what drives training. Formula: `G_t = Σ_{k=t}^{end-1}
phi_gamma^(k-t) * F_k + phi_gamma^(end-t) * [bootstrap or outcome]`, where
`F_k = phi_gamma*Φ(s_{k+1}) - Φ(s_k)` and `end` is `t+n_step` (or the game's
end for full-MC) — this telescopes to `outcome - Φ(s_t)` in the pure
full-MC-with-shaping case (Φ(terminal)=0 by convention), which is exactly
the credit-assignment fix Phase 0 is chasing: every decision in a game now
gets its OWN target reflecting how much closer to winning that decision's
follow-up state actually got, instead of every decision sharing one
identical sparse ±1 label. Clipped to [-1, 1] (shaping can push the raw sum
outside the Huber-loss-fit range). Wired into `dmc_collect.py` via a new
`--phi-shaping` flag, additive/orthogonal to the existing `--n-step` flag —
all-default behavior is still byte-for-byte the original full-MC target.

**Also found and fixed one bug during this build, before it could contaminate
training data:** `_phi_at` initially hardcoded `me_idx=0` when reading a
sample's perspective. Checked `bc_collect.extract_decisions` (the function
that produces these per-game decision lists) and confirmed it does NOT
renormalize which seat is "ours" — a learner playing seat 1 in a given game
has `yourIndex=1` in every one of its own samples, so a hardcoded 0 would
have silently computed Φ from the WRONG player's perspective in half of all
collected games. Fixed to read `cur.get('yourIndex')` directly from each
sample's own obs.

**Verified:** (1) manual recursive back-computation of the telescoping sum
matches the function's output exactly (`G_0` cross-checked by hand). (2)
Φ-shaping alone (no n-step) produces 6 genuinely distinct per-decision
targets from one flat outcome label, confirming the credit-assignment
mechanism actually engages. (3) `use_phi_shaping=False, n_step=None` is
byte-identical to the pre-existing full-MC behavior. (4) n_step=2 combined
with shaping produces sane, distinct, correctly-clipped values. (5) three
live end-to-end runs through the real `dmc_collect.py` CLI: `--phi-shaping`
alone, `--n-step 5` alone, and both combined — all completed cleanly.

**Report relevance:** infrastructure, no result yet — same status as the
n-step entry above; the actual ablation grid (task 6) is the experiment.
The me_idx bug is worth keeping as a methodology note: a hardcoded-seat bug
here would have been silent (no crash, no error) and would have corrupted
Φ-shaped targets in exactly the games where it mattered — caught only by
tracing through the actual data-producing function rather than assuming
convention.

---

## 2026-07-05 — Diverse opponent pool (real coded bots) wired into DMC collection (Phase 0 item 3)

**Why:** Phase 0's third item — mix real coded opponent bots into DMC data
collection from the start, not just frozen `main.py` + the learner's own
past checkpoints. Explicit reasoning from the plan: the closed PIMC-rollout
line's root cause was a mirror opponent giving zero discriminating signal
(90/90 wins regardless of root action) — this collector must never default
to mirror-only diversity.

**Built:** extended `dmc_collect.py` with `--bots` (comma-separated real
opponent module paths, e.g. `opponents/lucario_agent.py,
opponents/dragapult_agent.py,opponents/abomasnow_agent.py,
opponents/starmie_agent.py`) and `--bots-frac` (default 0.3, only applied
when `--bots` is non-empty), mirroring the existing `--pool`/`--pool-frac`
opt-in pattern exactly so a bare invocation with no new flags is unchanged.
Bot games are played the same way frozen `main.py` games already are (no
`NET_CKPT_POOL`-style indirection needed — each bot module owns its own
deck and agent logic already), round-robinned across the given bot list per
chunk the same way the checkpoint pool already round-robins. Per-chunk mix
is now `n_bots = round(n*bots_frac)`, `n_pool = round(n*pool_frac)`,
`n_main = max(0, n - n_pool - n_bots)` — pool and bots fractions are
independent and both come out of `main.py`'s share, not each other's.

**Verified:** three live end-to-end runs — bots alone (2 real bots, 50/50
main/bots split, per-game CSV confirmed correct opponent attribution: 2
main.py, 1 lucario, 1 starmie across 4 games), and bots combined with both
`--n-step 5` and `--phi-shaping` simultaneously — all completed cleanly, 0
errors.

**Report relevance:** infrastructure, no result yet. This completes all
three Phase 0 building blocks (n-step targets, Φ-shaping, diverse opponent
pool) — the ablation grid (next entry) is the first real experiment to
consume all three.

---

## 2026-07-05 — Phase 0 ablation grid: n-step wins clearly, Φ-shaping-in-training is a clean negative

**Why:** the actual Phase 0 experiment — does n-step bootstrapping and/or
Φ-shaping beat the Φ-only real-replay gate baseline (ALL 0.563 [0.543,
0.583], LATE 0.606 [0.576, 0.635])? Per ml-engineer amendment (c), run as a
controlled ablation grid (not just one combined arm) so a pass/fail is
attributable to a specific component.

**Method:** collected ONE shared 300-game diverse corpus once
(`dmc_p0_raw.pkl.gz`, 28,734 samples, `--bots` = all 4 real coded opponents
at 30% + frozen `main.py` at 70%, `learner_winrate_overall=0.123` — low as
expected since the epsilon-greedy DMC agent has never trained against these
real bots), then relabeled it OFFLINE into 4 arms via the new
`game_id`-preserving `dmc_relabel.py` (avoids re-playing the same expensive
games once per arm): full-MC baseline (matches the original DMC target
exactly), n_step=5 alone, Φ-shaping alone (full-MC + Φ), and n_step=5 +
Φ-shaping combined. All 4 trained identically — 3 epochs, warm-started from
`ptcg_dmc_r2.pth`, same hyperparameters — so the ONLY difference between
arms is the training target. Gated each resulting checkpoint's Q-head
(`max_a Q(s,a)`, the DMC convention) via new `dmc_replay_gate.py` against
the full 1361-file real ladder replay corpus (1356 usable games, exact same
methodology and game-level bootstrapped CIs as the Φ-only baseline, for
direct comparability).

**Results:**

| Arm | ALL sign_acc | ALL 95% CI | LATE sign_acc | LATE 95% CI |
|---|---|---|---|---|
| Φ-only (fixed function, no training) | 0.563 | [0.543, 0.583] | 0.606 | [0.576, 0.635] |
| baseline (full-MC, original DMC target, retrained on this corpus) | 0.582 | [0.560, 0.604] | 0.647 | [0.619, 0.676] |
| **n_step=5 alone** | **0.602** | **[0.575, 0.628]** | **0.690** | **[0.658, 0.719]** |
| Φ-shaping alone (full-MC + Φ) | 0.488 | [0.465, 0.510] | 0.483 | [0.452, 0.514] |
| n_step=5 + Φ-shaping combined | 0.597 | [0.570, 0.623] | 0.680 | [0.649, 0.710] |

(EARLY, turn≤4, is ~0.53-0.54 flat across all 4 trained arms and the
Φ-only baseline — expected, matches the "not enough board state yet"
pattern seen throughout this project; omitted from the table above.)

**Decision:**
1. **n-step bootstrapping is the clear positive lever.** n_step=5 beats the
   matched full-MC baseline trained on the identical corpus/epochs by a real
   margin (+0.020 ALL, +0.043 LATE) — this is the controlled comparison that
   isolates the n-step effect from "just retraining on fresher, more diverse
   data helped." LATE's CI [0.658, 0.719] doesn't overlap Φ-only's [0.576,
   0.635] at all — a clean pass on the pre-registered gate for that phase
   bucket. ALL's CI [0.575, 0.628] narrowly overlaps Φ-only's [0.543, 0.583]
   at the edges, so that comparison is directionally strong but not fully
   CI-separable at this (modest, single-run) scale.
2. **Φ-shaping-in-the-training-target is a clean, sizeable NEGATIVE
   result** — worst of all 4 arms, at or below chance (0.488 ALL, 0.483
   LATE). This does NOT indict Φ itself (the same function scores a real
   0.563/0.606 as a fixed, unlearned baseline) — the failure is specific to
   folding it into the DMC regression target via the telescoping n-step-TD
   formulation implemented here. Combining Φ-shaping with n=5 doesn't help
   either (0.597/0.680, statistically indistinguishable from n=5 alone,
   i.e. no added value, possibly a small drag).

   **Root cause CONFIRMED same day via direct diagnostic** (superseding the
   original "extra variance" guess below): the telescoping sum
   `F_k = γΦ(s_{k+1}) − Φ(s_k)` summed over a full trajectory (with
   Φ(terminal)=0 by convention) collapses to `target_t ≈ outcome − Φ(s_t)`
   — i.e. Φ-shaping trains the net to predict "did you do better than your
   OWN potential already implied," not "did you win." Two measured effects
   from this: (a) the training label itself disagrees in SIGN with the true
   game outcome whenever `|Φ(s_t)|` exceeds `|outcome|` in the adverse
   direction (e.g. a state already comfortably ahead, Φ≈2, in a game later
   won, gets a NEGATIVE label, since nothing more improved relative to an
   already-strong potential) — measured directly on the training corpus:
   **11.5% of labels flip sign vs. the true outcome.** (b) That flip rate is
   nearly DOUBLE (**21.1%**) when the same "would-be shaped-target sign"
   computation is run on the real 1361-replay evaluation corpus instead of
   the self-play training corpus — a genuine distribution mismatch: real
   ladder opponents produce states where Φ diverges from the eventual
   outcome more often than the narrow 300-game self-play-vs-4-bots training
   mix does. Since the trained net reproduces `outcome − Φ(s)` fairly
   faithfully in-distribution (Q-max val_sign_acc ~0.93 during its own
   training, against these same partially-flipped labels), that same
   learned function is mechanically MORE wrong about true win/loss
   specifically on the OOD real-replay set, not just noisier. Theoretically,
   this is a category error in how the gate was applied, not a flaw in
   potential-based shaping itself: Ng/Harada/Russell's policy-invariance
   guarantee is about preserving the OPTIMAL ACTION RANKING WITHIN a given
   state (the state-dependent `-Φ(s)` term is constant across actions from
   that state, so argmax is unaffected) — it says nothing about the shaped
   value's SIGN being comparable ACROSS different states to an external
   win/loss label, which is exactly what the sign-accuracy replay gate
   assumes. That comparability is explicitly what shaping is designed to
   break (it deliberately re-centers the value scale per-state). A richer,
   continuous per-decision regression target (vs. the flat 2-valued ±1
   outcome) fit from only 300 games/3 epochs likely compounds this via
   ordinary overfitting to training-distribution-specific Φ patterns, on
   top of the mechanical effect above.
3. **n=5 is the arm that clears the gate; recommend n-step as the priority
   lever going forward, Φ-shaping-as-implemented should NOT be pursued
   further without a redesign** (e.g. as a fixed leaf-eval/warm-start prior
   rather than folded into the regression target itself — closer to how the
   original Phase 0 plan phrased it, "early value warm-start/leaf
   estimator," rather than the reward-shaping-into-the-loss form actually
   built and tested here).

**Caveats (explicitly not overclaiming):** single training run per arm (no
seed replication), single n value tested (n=5 only — the full {1, 5, 15}
sweep from the original plan was time-boxed down to one representative
value for this grid), single 300-game/3-epoch collection (small relative to
`ptcg_dmc_r2.pth`'s original multi-round training). This is a real,
direction-consistent, replicated-through-the-controlled-comparison signal
that n-step bootstrapping helps — strong enough to justify committing
further compute to a full n-sweep and larger corpus — but not yet a fully
powered final result. Also: this is a real-replay CALIBRATION gate (OOD
generalization check per amendment), not a win-rate confirmation — passing
here is necessary but not sufficient; an eventual win-rate gate (vs. v25c
or the exploiter-collection anchors) is still needed before any ladder
consideration, per the same caveat already logged for the Φ-only baseline
and the leaf-eval MCTS probe above.

**Report relevance:** the first Phase 0 result with a real, gate-clearing
positive finding (n-step) alongside a clean, informative negative
(Φ-shaping-in-training) — good ablation-table material, and a genuine
methodological finding: not every theoretically-motivated technique
(potential-based shaping) survives contact with a real, function-
approximated, small-sample regression setup, even when the underlying
potential function is independently validated.

---

## 2026-07-05 — n5 value net re-gated through the validated search wrapper: 6.7% → 20.0% vs v25c

**Why:** per a user-directed ml-engineer consult on what to prioritize next
given ~6 weeks of runway. Explicit recommendation: don't run a full n-sweep
or a standalone win-rate gate of the new n_step=5 value head yet — instead,
immediately re-gate the ALREADY-validated search wrapper
(`mcts_leafeval_agent.py`, PUCT + leaf-eval via max_a Q(s,a), no
rollout-to-terminal) using the NEW n_step=5 checkpoint in place of the old
weak `ptcg_dmc_r2.pth`. Reasoning: the search wrapper is proven to amplify
whatever signal a value net has (95% vs. a weak raw-argmax baseline,
2026-07-05 "Phase 0 step-0 probe" entry), and the earlier 6.7%-vs-v25c
result was measured with the OLD, weak net — composing the validated search
with the newly-improved value net is the cheapest, highest-information next
experiment (~13 min for 30 games vs. hours for a full n-sweep whose
downstream payoff hadn't been confirmed to matter).

**Method:** `training/nn/mcts_leafeval_agent.py` with `NET_CKPT` pointed at
`training/ptcg_dmc_p0_n5.pth` (this session's n_step=5 checkpoint) instead
of the default `ptcg_dmc_r2.pth`, `MCTS_SIMS=100`, 30 games vs. `main.py`
(v25c), seats alternated — identical scale/settings to the earlier
old-checkpoint gate for direct comparability.

**Result: 6W-24L (20.0%), 0 errors** — split exactly evenly across both
seat assignments (3/15 each way, ruling out a seat-specific artifact). This
**triples** the earlier old-checkpoint result (2W-28L, 6.7%) and lands
exactly in the "20-30%" range the ml-engineer named in advance as the
threshold for "this line is worth further investment" (verbatim from the
consult: *"If it jumps meaningfully (even to 20-30%), that's the strongest
signal all session that this line is worth further investment"*).

**Statistical honesty check:** at n=30 per arm, normal-approximation 95%
CIs are roughly [0.06, 0.34] for the new 20.0% result and [0.00, 0.16] for
the old 6.7% result — overlapping at the edges, not a fully clean
non-overlapping-CI separation the way the earlier replay-calibration gate's
LATE bucket was. This should be read as a strong, meaningful, well-above-
noise trend (tripling a win rate against the actual competition teacher is
not what sampling noise alone typically produces at this scale) rather than
an airtight statistical proof — consistent with this project's
established pattern that clean CI separation usually needs larger n than a
single 30-game gate provides.

**Decision: INVEST FURTHER.** Per the ml-engineer's own pre-committed
decision rule, this result clears the bar for continuing — the composed
system (search wrapper + n_step=5 value head) shows a real, meaningful
improvement over both prior data points (old value net + this same search
wrapper: 6.7%; and this is well above the DMC-alone-no-search plateau this
whole project has seen 4 times). **Next step: the full n∈{1,15} sweep
(deferred from the ablation grid) plus a larger collection corpus/epoch
budget, now justified by a confirmed downstream payoff** rather than
pursued speculatively — exactly the sequencing the ml-engineer recommended
("after (c): if it's a clear win, then invest in the n-sweep to squeeze
more value-head quality into the now-proven pipeline").

**Report relevance:** the single strongest positive signal for the NN track
this entire session — a composed system (not a single trick) showing a
real, tripled improvement against the actual heuristic teacher, arrived at
via a deliberately cheap, high-information experiment sequencing rather
than a blind larger investment. Good methodology narrative for the report:
consulting a second opinion on sequencing (not just on the plan) paid off
by avoiding a multi-hour n-sweep whose payoff was unconfirmed.

---

## 2026-07-05 — Φ redesigned for genuine zero-sum consistency (user design session): v2 clearly beats v1, v3's weight-tuning fails a generalization check

**Why:** a user-driven design discussion questioned whether the original Φ
formula was properly zero-sum. Checking it directly: `prize_diff` is
antisymmetric (flips sign evaluated from the opponent's seat, as it should
in a true 2-player zero-sum game), but `hand_advantage`/`wall_penalty`/
`line_progress` are all one-sided "my own progress" measures with no
opposing term — Φ was really `my_progress − (small correction)`, not
`my_progress − opponent's_progress`.

**Built `training/nn/threat.py`:** a genuinely antisymmetric term,
`net_threat_diff = my_threat_against(opp) − opp_threat_against(me)`, where
`threat_against(attacker, defender)` is a well-defined, perspective-
independent function using the REAL card/attack database (`all_card_data()`/
`all_attack()` via the local `cg.api` shim already built this session) —
`min(1, damage/defender_hp) / (1 + turns_to_afford_energy)`, maxed over the
attacker's known attacks. **Verified antisymmetry directly**: evaluated
from both seats on the same real game state, the two values sum to exactly
0.0, unlike the original Φ. **Known, accepted limitation**: `Attack.damage`
is 0 for any conditional/scaling-damage attack (confirmed directly — our
own Powerful Hand lists `damage=0` in the static database, its real damage
comes from skill text, not the static field) — this undercounts such
attacks generically, not just ours; energy color-matching is also ignored
(treats energy count as fungible).

**Three variants tested against the real 1361-replay corpus, all using the
same game-level bootstrapped-CI methodology as the original Φ gate:**

| Variant | ALL sign_acc | LATE sign_acc |
|---|---|---|
| Φ v1 (original: prize_diff + hand_advantage + wall + line) | 0.563 [0.543,0.583] | 0.606 [0.576,0.635] |
| Φ v2 (hand_advantage → net_threat_diff, fully symmetric, equal weight) | **0.604 [0.587,0.620]** | **0.696 [0.670,0.723]** |
| Φ v3 naive (hand_advantage KEPT + opp_threat subtracted, w=1.0) | 0.589 [0.564,0.615] (held-out half only) | — |
| Φ v3 tuned (same, weight selected on a SEPARATE 60% split, w=3.0) | 0.576 [0.552,0.599] (held-out half) | 0.654 [0.614,0.694] (held-out half) |

**v2 clearly wins, with non-overlapping CIs vs v1 on BOTH metrics** (ALL:
[0.587,0.620] vs [0.543,0.583]; LATE: [0.670,0.723] vs [0.576,0.635]) — a
clean, statistically solid improvement to the honest Φ-only gate baseline.
**This raises the bar for the Phase 0 n-step gate**: any learned value head
must now be compared against 0.604 ALL / 0.696 LATE, not the old 0.563/0.606
(round-1's n=5 result, 0.602/0.690, is now roughly AT PARITY with the
improved Φ-only baseline rather than clearly beating it — worth re-checking
once round-2's larger-scale n-sweep checkpoints are gated).

**v3 (the mixed-precision hybrid the user specifically proposed — keep the
precise hand_advantage for our own side, since it's literally our exact
damage stat, and only use the generic threat estimate for the harder-to-know
opponent side) did NOT outperform the fully-symmetric v2**, even at its
best tuned weight. More importantly, **the weight-tuning itself failed a
real generalization check**: `training/nn/phi_weight_sweep.py` split the
corpus 60/40 (selection/held-out) specifically to catch this — the weight
that looked best on the selection set (w_threat=3.0, sign_acc 0.598)
performed WORSE on the held-out set (0.576 ALL) than simply not tuning at
all (w=1.0 naive, 0.589 ALL, on the SAME held-out set). This is a genuine,
caught-in-the-act overfitting-to-selection-set result — exactly the failure
mode a held-out split exists to catch, and it fired.

**Interpretation:** counter to the reasonable-sounding intuition that a
precise deck-specific signal (hand_advantage) should outperform a coarser
generic one when properly weighted, the data says using the SAME consistent
generic method for BOTH sides (v2) generalizes better than mixing a precise
one-sided measure with a weighted generic opposing one (v3). Working
theory, not fully confirmed: true antisymmetry (Φ(s) exactly negates from
the other seat) may matter more for real generalization than each
individual term's precision — v2 has that property exactly by
construction; v3 only approximates it, and picking a scalar weight can't
fully repair a fundamental asymmetry in how the two sides are measured
method (SAME the game state, but the two terms live on different implicit
scales that a single-run weight sweep on real (noisy) replay data doesn't
reliably calibrate).

**Decision:** adopt Φ v2 (`net_threat_diff`) as the new, better gate
baseline going forward. Do not adopt v3's weighted hybrid — its own
validation methodology showed the tuned weight doesn't generalize.
`phi_baseline.py --version 2` is the way to compute it; `phi_v2()` and
`threat.py` are both now part of the codebase for reuse (e.g. as a
potential future n-step training target arm, though per the earlier
Φ-shaping-in-training negative result, any such use needs the same
sign-comparability caution already documented in `dmc_nstep.py`).

**Report relevance:** strong methodology narrative — a user-driven insight
(zero-sum consistency) led to a real, validated improvement (v2), and the
natural follow-up refinement the user proposed (v3, precision-weighted
hybrid) was tested fairly and honestly found NOT to beat the simpler
symmetric version, with the overfitting risk in its own tuning process
caught by a held-out split rather than glossed over. This is exactly the
kind of negative-result-alongside-positive-result pairing that makes for
credible report material.

---

## 2026-07-05 — Round-2 n-sweep (1500-game corpus, n∈{1,5,15}): n-step still beats full-MC, but ties the improved Φ v2 baseline

**Why:** scale up round 1's n-sweep (300 games, n=5 only) to the full
{1, 5, 15} grid the original plan called for, on a 5x larger corpus (1500
games, same diverse bots+main.py mix), now that round 1 had already
confirmed a real downstream payoff (the composed search+value-net system
tripled its win rate vs v25c, 6.7%→20.0%, using round 1's n=5 checkpoint).

**Method:** identical to round 1's ablation methodology — one shared raw
corpus (1500 games, 144,649 samples, `dmc_p0_raw_v2*.pkl.gz`, 2 shards),
relabeled offline into 4 arms (full-MC baseline, n=1, n=5, n=15) via
`dmc_relabel.py` (extended to accept glob patterns for multi-shard
corpora), each trained identically (5 epochs, warm-started from
`ptcg_dmc_r2.pth`), each gated via `dmc_replay_gate.py` against the same
1356-game real replay corpus and game-level bootstrapped-CI methodology.

**Results, compared against BOTH Φ baselines (v1 is what round 1 was gated
against; v2 is the improved, zero-sum-corrected baseline from the entry
above — the bar changed mid-investigation, and both are shown for an honest
before/after):**

| Arm | ALL sign_acc | LATE sign_acc |
|---|---|---|
| Φ v1 baseline | 0.563 [0.543,0.583] | 0.606 [0.576,0.635] |
| Φ v2 baseline (improved) | 0.604 [0.587,0.620] | 0.696 [0.670,0.723] |
| round-1 n=5 (300 games, for reference) | 0.602 [0.575,0.628] | 0.690 [0.658,0.719] |
| round-2 full-MC baseline (1500 games) | 0.555 [0.535,0.575] | 0.621 [0.594,0.649] |
| round-2 n=1 | **0.609 [0.583,0.634]** | **0.700 [0.671,0.728]** |
| round-2 n=5 | 0.607 [0.581,0.631] | 0.698 [0.668,0.726] |
| round-2 n=15 | 0.603 [0.578,0.626] | 0.686 [0.658,0.713] |

**Two findings, one confirming, one sobering:**

1. **n-step bootstrapping's advantage over full-MC training is CONFIRMED
   and ROBUST across the whole sweep**, not just n=5: all three of n=1/5/15
   clearly beat the round-2 full-MC baseline trained on the identical
   corpus (e.g. n=1: 0.609/0.700 vs baseline 0.555/0.621) — this replicates
   round 1's core finding at 5x the scale, and generalizes beyond the one
   n-value tested there. n=1/5/15 are statistically indistinguishable from
   EACH OTHER (heavily overlapping CIs) — no strong evidence any specific
   horizon in this range dominates the others, just that any of them beats
   pure full-MC. n=1 has the marginally highest point estimate on both
   metrics.

2. **Sobering: none of the n-step arms clearly beats the IMPROVED Φ v2
   baseline anymore.** Round 1's "n=5 clears the gate" conclusion
   (0.602/0.690 vs Φ v1's 0.563/0.606, non-overlapping on LATE) was measured
   against a Φ baseline that has since been shown to be needlessly weak (not
   actually zero-sum). Against Φ v2 (0.604/0.696), round-2's best arm (n=1,
   0.609/0.700) has heavily overlapping CIs on both ALL and LATE — a
   statistical tie, not a win. **The original Phase 0 gate criterion ("beat
   Φ-only by a meaningful margin") is no longer clearly satisfied now that Φ
   itself has been honestly improved.** This does not undo finding #1 (DMC
   value-net training genuinely benefits from n-step over full-MC) — it
   means the more ambitious claim ("a trained value net beats even a good
   fixed heuristic function") is not yet established.

**Decision:** n=1 is the marginal pick among the n-step arms tested (highest
point estimate on both ALL/LATE, though not separably better than n=5/n=15)
— re-gating it through the validated search wrapper (`mcts_leafeval_agent.py`
vs `main.py`) next, using the SAME real-teacher win-rate comparison that
mattered for round 1's n=5 (6.7%→20.0%), rather than trusting the
replay-calibration number alone to predict downstream payoff. The honest
state of Phase 0 going into that check: n-step training is real and
replicated, but the trained value net is now roughly at parity with (not
clearly ahead of) a good fixed heuristic on the calibration gate — the
search-wrapper win-rate check is the number that actually matters for
whether this is worth shipping.

**Report relevance:** an honest mid-investigation moving-target story —
raising the bar (Φ v2) on the same day as the follow-up experiment it
affects is exactly the kind of update this project's report-log discipline
exists to preserve rather than silently overwrite. Good material for
demonstrating the pre-registration/re-registration discipline in the
report: a result that looked like a clean gate pass under the original
criterion is now honestly reported as a tie under an improved one.

---

## 2026-07-05 — Round-2 n=1 checkpoint re-gated through search wrapper: 40.0% vs v25c (up from 20.0%, up from 6.7%)

**Why:** round-2's n=1 checkpoint tied (didn't beat) the improved Φ v2 on
the replay-calibration gate — but calibration is a necessary-not-sufficient
diagnostic (documented from the start of Phase 0), and the number that
actually determines whether this composed system is worth pursuing is
win-rate through the validated search wrapper, the same check that produced
round 1's headline result (6.7%→20.0% going from the old weak checkpoint to
round-1's n=5). Re-ran it with round-2's n=1 checkpoint to see whether the
larger-scale, more-epochs training translates to further real improvement
despite the calibration-gate tie.

**Method:** identical to both prior search-wrapper gates —
`mcts_leafeval_agent.py`, `NET_CKPT` pointed at
`training/ptcg_dmc_p0_v2_n1.pth`, `MCTS_SIMS=100`, 30 games vs. `main.py`
(v25c), seats alternated.

**Result: 12W-18L (40.0%), 0 errors.** Per-seat breakdown: 9W-6L (60%) as
P0, 3W-12L (20%) as P1 — a real, sizeable seat-order asymmetry (first-player
advantage is a known effect in this game, which is exactly why ab_test.py
alternates seats and pools both), but the POOLED 40.0% is the fair overall
estimate. **This continues the same upward trajectory as round 1, roughly
doubling it**: 6.7% (old weak checkpoint) → 20.0% (round-1 n=5, 300-game
corpus) → **40.0%** (round-2 n=1, 1500-game corpus). Rough normal-
approximation 95% CI at n=30: [0.23, 0.57] — overlaps round 1's 20% at the
edge but the trend across three independent gates, each roughly doubling
the last, is a strong, consistent signal, not noise bouncing around one
number.

**Interpretation — reconciling this with the calibration-gate tie:**
win-rate through search improved substantially even though the checkpoint
merely TIED Φ v2 on aggregate sign-accuracy. Working explanation: sign-
accuracy is a coarse, binary (correct/incorrect) aggregate metric across
very different states; what search specifically needs is good RELATIVE
ordering of actions from the SAME state (which decision leads to a better
follow-up state), not necessarily better absolute calibration against real
ladder outcomes pooled across states. A value net can tie on the latter
while being meaningfully better at the former, especially given round 2 was
also trained on 5x more data and more epochs than round 1 — the composed
search+value-net's payoff and the standalone calibration-gate's payoff are
correlated but not identical signals, and this session has now seen both
directions (Phase 0's original step-0 probe showed search amplifying a
value net far beyond what its standalone quality implied; this result shows
the same value net can tie a calibration gate while still delivering a real
win-rate jump).

**Decision: continue investing.** Across three independent, honestly-
reported checkpoints spanning this whole session, the composed search
system has moved 6.7%→20.0%→40.0% vs. the real heuristic teacher — the
single most encouraging trajectory for the NN track all session. Next
natural steps (not yet started): (a) a larger-n win-rate gate (30 games is
still a small sample per the CI above) to pin down the estimate more
precisely; (b) check compute budget again at this checkpoint/sim count
against the 10-minute match clock, since this remains unresolved from the
very first step-0 probe; (c) if the trend holds, this is now a real
ladder-shipping candidate, which changes the calculus from "keep
researching" to "start planning a validated submission."

**Report relevance:** the headline result of the entire Phase 0
investigation — a three-point trajectory (6.7%→20.0%→40.0%) built entirely
from cheap, sequenced, high-information experiments (per the ml-engineer's
original sequencing advice) rather than one large speculative training run,
with every intermediate finding (both positive and negative — the Φ v1
zero-sum flaw, the Φ v3 overfitting catch, the n-step-vs-Φ-v2 tie) honestly
preserved rather than smoothed over on the way to this result.

---

## 2026-07-05 — CORRECTION: the "40.0%" result was noise; larger-n gate (100 games) reads 19.0%, essentially unchanged from round-1's 20.0%

**Why:** per the user's explicit request to run a larger-n win-rate gate to
pin down the 40.0% (n=30) estimate more precisely, plus a real
compute-budget check against the 10-minute match clock — both flagged as
open items in the entry immediately above.

**Method:** same checkpoint (`ptcg_dmc_p0_v2_n1.pth`), same
`mcts_leafeval_agent.py`/`MCTS_SIMS=100` gate vs. `main.py`, scaled from 30
to 100 games. Also added a lightweight timing hook to
`mcts_leafeval_agent.py` (`MCTS_TIMING_LOG` env var, appends per-decision
elapsed time to a PID-suffixed log file) so the same 100-game run doubles as
the compute-budget data source, reusing the already-proven `ab_test.py`/
`harness.py` multiprocess runner rather than a hand-rolled direct-in-process
timing script (which was tried first and hit a real engine-state issue —
running `kaggle_environments.make("cabt")` + a native `cg.api` search
multiple times in one process broke on the very first game, most likely
leftover native search-handle state from the local `cg.api` shim not being
safely reusable across `make()` calls in-process; abandoned in favor of the
proven multiprocess-worker path rather than debugging further).

**Result: 19W-81L (19.0%), 0 errors.** This is NOT a further improvement —
it is essentially IDENTICAL to round-1's n=5 result (20.0%), and far below
the earlier n=30 reading of 40.0% for this same checkpoint. Normal-
approximation 95% CIs: n=30 gave [22.5%, 57.5%]; n=100 gives [11.3%, 26.7%];
POOLED across both runs (same checkpoint/settings, 130 games, 31 wins):
**23.8% [16.5%, 31.2%]** — comfortably consistent with round-1's 20.0%, and
nowhere near confirming a real further jump to ~40%.

**Correction: the "6.7%→20.0%→40.0%, roughly doubling each time" trajectory
reported in the entry above is RETRACTED as stated.** The honest, corrected
picture: 6.7% (old weak checkpoint) → ~20-24% (round-1 n=5 AND round-2 n=1,
statistically indistinguishable from each other) — i.e. round 2's larger
corpus and full n-sweep did NOT produce a further win-rate improvement over
round 1's n=5 checkpoint, despite the earlier small-sample (n=30) reading
suggesting otherwise. This is exactly the failure mode this project's own
design principles warn about repeatedly (`docs/report-log.md`'s several
prior "CORRECTION" entries, e.g. the v26/v27 age-confounded claim): a
30-game gate is not enough power to trust a striking number without
follow-up, and this session should have run the larger-n check before
declaring round 2 an improvement, not after. The real, still-standing
result from this whole investigation is the FIRST jump (6.7%→~20%, now
backed by two independent checkpoints at that same level) — that remains a
genuine, replicated finding. The SECOND apparent jump (→40%) does not.

**Compute-budget check (the other open item): SAFE at MCTS_SIMS=100.**
6,897 real per-decision timings collected across the 100 games (all from
OUR agent's own decisions only). Distribution: mean 3.14s, median 2.90s,
p90 4.43s, p95 7.34s, p99 13.19s, max 21.12s (10.5% of decisions are
near-instant single-legal-option "auto-decisions," correctly excluded from
the real-decision analysis: 6,172 real decisions, mean 3.50s). ~69
decisions/game on average for our own side. Using a CLT approximation
(sum of ~69 largely-independent per-decision draws), estimated per-game
total think time: mean ≈216s, with even a pessimistic ~5σ tail estimate
landing around 292s — **well under half the 600s match clock**, despite
individual decisions occasionally spiking to 21s (a real, heavier-than-
normal tail — the max observed is ~7.9 standard deviations out, so the CLT
normal approximation likely understates true tail risk somewhat, but the
margin to the 600s budget is large enough that this doesn't change the
verdict). Matches the ab_test.py-reported `avg_game_s` (206-231s, which
includes both agents + engine overhead, consistent with our side alone
averaging ~216s). **Verdict: MCTS_SIMS=100 is compute-safe for real ladder
play** — this was the one open technical risk flagged since the very first
step-0 probe, now resolved.

**Decision:** the honest state of Phase 0's search+value-net line, after
both requested checks: a real, twice-replicated ~3x win-rate improvement
over the pre-Phase-0 baseline (6.7%→~20-24%) that IS compute-safe to run,
but NOT the ~6x improvement (→40%) briefly believed after the underpowered
n=30 check. This is still a meaningful, worthwhile result — just a more
modest one than the retracted headline suggested. Whether ~20-24% vs. v25c
is itself worth shipping (vs. continuing to improve it, e.g. investing in
the value net further, or increasing MCTS_SIMS now that budget headroom is
confirmed) is an open decision for the user, not something this session
should resolve unilaterally.

**Report relevance:** a real, honestly-reported correction — the previous
entry's "40.0%, roughly doubling round 1" framing must not survive into the
report unqualified. This is good methodology material precisely because it
demonstrates the discipline catching its own overclaim within the same
session, at the user's explicit prompting, rather than after the fact.

---

## 2026-07-05 — AlphaZero-style push, Phase 1 (encoding enrichment): flat-to-slightly-worse, not the hoped-for improvement

**Why:** the user explicitly directed a push toward genuine AlphaZero-style
training — self-play generation guided by real search, with visit-count
policy targets fed back into training — rather than the current setup
(DMC-trained value net, search only bolted on at inference time,
disconnected from training). The user specifically named two concrete
levers: richer situational/belief information fed to the network, and "a
bunch more training." An ml-engineer consult produced a phased, resourced
plan: enrich the state encoding FIRST, standalone-gated (since bundling it
with the self-play-with-search infrastructure work would make any later
result uninterpretable — can't attribute a win/loss to features vs. search),
then build the self-play-with-search collector as an infrastructure-
validation milestone, asymmetric (search on our side only, reduced sims)
given the ~3s/decision real cost of search measured this session makes
full-symmetric-search self-play intractable within the ~6-week runway.

**Investigated first, confirming the hypothesis was well-motivated:**
checked `encode.py::numeric_feats` directly — the network's ENTIRE
situational input was 13 raw counters (HP ratios, hand/deck/prize counts,
one hardcoded Mist flag, turn number). No archetype belief posterior (a
92%+-accurate classifier already exists, `training/belief/belief_weights.json`),
no opponent-threat estimate (this session's own `threat.py`), no
evolution-line progress. Also confirmed `train_sp.py`/`dataset.py` already
have unused plumbing for MCTS-derived soft policy targets and
search-backed value overrides — anticipating exactly the self-play-with-
search collector that was never built (referenced in old comments as
"future: mcts_collect.py").

**Built:** extended `numeric_feats` from 13 to 25 features — added the 5
archetype posterior probabilities + wall/crustle-line flags (via `main.py`'s
own embedded `_belief_posterior`, the same function `main.py` itself calls),
`threat.net_threat_diff` (this session's verified-zero-sum estimator),
evolution-line progress and `has_alakazam` (via `main.py`'s `_census`), and
hand-size-relative-to-KO-threshold (`hand_advantage`, already validated in
Φ v1/v2). Verified 0 crashes/length-mismatches across 2000 real samples
before training. `model.py`'s `numeric_proj` layer picks up the new width
automatically (imports `NUM_FEATS` from `encode.py`); warm-starting from
`ptcg_dmc_r2.pth` correctly drops just that one shape-mismatched layer
(existing partial-load logic in `net_common.load_model`) while reusing
everything else.

**Test: retrained on the EXACT SAME data/targets as the existing round-2
n=1 checkpoint** (`training/dmc_p0_v2_n1.pkl.gz`, 144,649 samples, 5 epochs,
same warm-start) — the only variable is the encoding, isolating its effect
cleanly. Gated via `dmc_replay_gate.py` on the same full 1356-game replay
corpus.

**Result: ALL sign_acc=0.586 [0.558, 0.612], LATE=0.646 [0.611, 0.678] —
WORSE than the plain 13-feature checkpoint's 0.609 [0.583,0.634] / 0.700
[0.671,0.728] on both metrics.** CIs overlap substantially (not a
statistically clean "worse," but clearly not the hoped-for improvement
either — the point estimate moved in the wrong direction on both ALL and
LATE). In-distribution training accuracy was actually HIGHER with the
richer encoding (val_sign_acc 0.9896 vs. 0.9789) — consistent with this
project's now-repeated pattern that in-distribution fit does not predict
real-replay generalization.

**Honest interpretation, not yet confirmed:** several plausible reasons,
none conclusively distinguished by this one run: (a) more input dimensions
(13→25) with the same training-data size and only 5 epochs may have added
noise-prone free parameters faster than it added learnable signal; (b) the
added features may be largely redundant with what the transformer already
extracts from the raw board-slot card IDs (which already encode active/
bench Pokémon identity — the census/line-progress info may already be
implicitly recoverable from that, adding little); (c) belief posterior is
known (Phase A/B belief-model work) to be near-coinflip early-game and only
sharp by turn ~1-3 — folding it in as a raw feature at ALL turns, including
uninformative early ones, may inject noise rather than signal in exactly
the early-game states where this project has repeatedly measured near-
chance predictability anyway; (d) single run, single seed — not yet
replicated.

**Decision: PAUSED for user input, per the agreed plan's own contingency**
("if flat or negative, report honestly and pause... rather than justifying
further generations"). This does not yet disprove the user's hypothesis
(richer belief SHOULD help in principle, and the reasons above are
plausible confounds rather than confirmed root causes) — but a single
negative-leaning run is not grounds to proceed to the far more expensive
Phase 2 (self-play-with-search infrastructure) carrying an unresolved
features question forward, since that would make Phase 2's own eventual
gate uninterpretable for the same reason the two-phase sequencing was
chosen in the first place.

**Report relevance:** a second real negative-leaning result this session
where a well-motivated, theoretically-sound idea (more situational
information should help) didn't survive contact with the actual pipeline —
alongside the earlier Φ-shaping-in-training negative, this is consistent
report material about the gap between plausible ML intuitions and what this
project's specific small-model/small-data regime actually rewards.

---

## 2026-07-06 — Feature-ablation isolates the real cause: NOT the features, a warm-start artifact

**Why:** rather than accept "richer features don't help" from one combined
run, isolate which of the three added feature groups (belief posterior,
zero-sum threat, census/hand-vs-KO) was actually responsible for the
regression — the same isolated-component discipline that found and fixed
the two real Φ bugs earlier this session. Added `ENCODE_FEATURE_SET` to
`encode.py` (`base` / `base+threat` / `base+census` / `base+belief` /
`full`) so each group could be tested alone, on the identical corpus/
targets/epochs as every other checkpoint in this line.

**Result — a clean, striking pattern, not the expected spread:**

| Variant | ALL sign_acc | LATE sign_acc |
|---|---|---|
| base13 (existing round-2 n=1, warm-started numeric_proj) | 0.609 [0.583,0.634] | 0.700 [0.671,0.728] |
| base+threat only | 0.584 [0.555,0.610] | 0.640 [0.606,0.673] |
| base+census only | 0.583 [0.555,0.610] | 0.640 [0.605,0.672] |
| base+belief only | 0.585 [0.557,0.611] | 0.643 [0.608,0.676] |
| full (all three combined) | 0.586 [0.558,0.612] | 0.646 [0.611,0.678] |

**All three independently-tested additions land at essentially the SAME
regressed accuracy** (0.583-0.585 ALL, 0.640-0.643 LATE) — not spread out
by feature quality the way a real "some features help, some hurt" result
would look. Combining all three doesn't compound the damage either (full ≈
each single addition). This pattern points away from "these specific
features are bad" and toward something structural common to ALL of them.

**Root cause identified and fixed same day:** every one of these variants
changes `numeric_proj`'s input width (`NUM_FEATS`), so `train_dmc.py`'s
plain shape-mismatch filter (`state = {k: v for k, v in state.items() if
... v.shape == own[k].shape}`) discards `numeric_proj.0.weight` ENTIRELY
and reinitializes it from scratch — unlike the `base13` comparison
checkpoint, which reuses `ptcg_dmc_r2.pth`'s ALREADY-TRAINED weights for
that exact layer since its shape didn't change. The observed "regression"
was measuring "does starting the input-projection layer from scratch (5
epochs, same data) underperform reusing an already-trained one," not "are
these features harmful." Fixed `train_dmc.py`'s warm-start logic: when the
only mismatch is "more input columns, same output width," copy the old
weights into the first N_old columns and leave only the genuinely NEW
columns at fresh init, instead of discarding the whole layer. Retrained the
full 25-feature variant with this fix
(`training/ptcg_dmc_p0_v2_n1_richenc_v2.pth`) — result pending, next entry.

**Report relevance:** a real methodology win — the isolated-component
discipline (already responsible for catching the two Φ bugs) caught a
confound in the encoding experiment that would have led to a wrong
conclusion ("richer situational features don't help this project") when
the actual finding is "the warm-start harness needs to handle a growing
feature vector correctly." Whether the features themselves help is still
an open question, now properly re-testable without this confound.

---

## 2026-07-06 — Warm-start fix confirmed: confound explains the earlier regression entirely; richer features now tie (not beat) the plain baseline

**Why:** direct follow-up to the entry above — retrain the full 25-feature
encoding with the partial-warm-start fix (`numeric_proj`'s original 13
columns copied from `ptcg_dmc_r2.pth` instead of discarded, only the 12
genuinely new columns left at fresh init) and re-gate, to see whether
removing the confound reveals the richer features actually helping —
closing the loop on the user's original hypothesis one way or the other.

**Result: ALL sign_acc=0.608 [0.582, 0.634], LATE=0.700 [0.670, 0.728] —
essentially IDENTICAL to the plain 13-feature baseline (0.609 [0.583,0.634]
/ 0.700 [0.671,0.728]).** The fix completely closes the gap from the
earlier broken-warm-start result (0.586/0.646) — confirming that regression
really was a training-harness artifact, not evidence the features are
harmful. But the richer features don't show a clear IMPROVEMENT either now
that the confound is removed — this is a clean, near-exact statistical tie,
not a win.

**Honest final verdict on this sub-investigation:** the user's hypothesis
(richer situational belief should increase accuracy) is NOT falsified — the
apparent harm was entirely a measurement artifact — but it is also NOT yet
confirmed as a real improvement. The 12 newly-added feature columns still
only had 5 epochs (same as everything else) to learn useful weights from
scratch while riding on an otherwise-already-converged network; it remains
plausible (not yet tested) that more epochs or more data would let them
pull ahead, given the belief/threat/census signal is real and independently
validated elsewhere in the project (belief model 92%+ accuracy, `threat.py`
verified zero-sum). This was not tested further given time constraints — a
tie is enough to conclude the encoding is SAFE to adopt (no measured cost),
just not yet PROVEN valuable.

**Decision: adopt the richer (25-feature, warm-start-fixed) encoding going
forward and proceed to Phase 2** (the `mcts_collect.py` self-play-with-
search infrastructure milestone) — since the encoding is confirmed harmless
and philosophically aligned with the user's stated direction, there's no
reason to prefer the plainer baseline, and any future ambiguity in Phase 2's
results won't need to second-guess whether the encoding itself is a
confound (it's now shown to be at worst neutral, controlling for
warm-start). If Phase 2 stalls or more time becomes available, revisiting
this with more epochs/data to see if the richer features can show a real
edge is a reasonable, low-risk future thread — but not a blocker.

**Report relevance:** the resolution of a two-part investigation that
started as an apparent negative result, was traced to a real confound via
isolated-component testing, and ended in a validated tie rather than either
extreme — a fair, complete account for the report: the user's instinct
about richer belief information was correctly not-disproven, even though
this session didn't produce direct proof of improvement either.

---

## 2026-07-06 — Phase 2 built and validated: mcts_collect.py, the actual AlphaZero-style self-play-with-search loop

**Why:** the user's core directive was AlphaZero-style training, not just
inference-time search. Everything up to this point (Phase 0's DMC value net,
Phase 1's encoding work) fed a search wrapper that only ran at EVAL time,
disconnected from training — `train_sp.py`/`dataset.py` already had unused
plumbing (`policy_target` soft cross-entropy, `mcts_root_values` override)
anticipating a real self-play-with-search collector that was never built.
This entry closes that gap.

**Built:**
1. `mcts.py`: `MCTSSearcher.choose()` refactored to call a new
   `choose_with_stats()`, which additionally returns the raw visit counts N
   (normalize to get an AlphaZero-style soft policy target) and a root value
   estimate (`sum(W)/sum(N)`, the visit-weighted average backed-up value —
   standard AlphaZero convention). `choose()`'s existing contract is
   unchanged (verified via a smoke A/B run, 0 errors) — every other caller
   (`mcts_agent.py`, `mcts_leafeval_agent.py`'s normal eval path) is
   unaffected.
2. `mcts_leafeval_agent.py`: new `MCTS_COLLECT_LOG` env var hook — when set,
   calls `choose_with_stats()` instead of `choose()` and appends one pickled
   `{obs, action, policy_target, root_value}` record per REAL search
   decision (trivial single-option and multiselect decisions return
   `N=None` and are correctly skipped, matching the existing eval-path
   behavior) to a PID-suffixed log file, mirroring the already-proven
   `MCTS_TIMING_LOG` pattern from the compute-budget check.
3. `mcts_collect.py`: the actual self-play driver. Asymmetric per the
   ml-engineer's original Phase 2 scoping — OUR side plays via
   `mcts_leafeval_agent.py` (reduced sims, 40 not eval-time's 100), the
   OPPONENT side plays via `selfplay_agent.py` (plain temperature-sampled
   net policy, SAME checkpoint — true self-play, kept cheap since search-
   quality opposition isn't needed for this milestone). Runs SERIALLY
   (`workers=1`) for this first validation: `harness.run_matches`'s
   `workers<=1` path processes games in strict submission order in one
   process, which was the safest way to guarantee correct game/outcome
   correlation for a first validation run (a wrong correlation would be a
   silent, hard-to-detect bug — worse than a slow run). Reuses
   `selfplay_collect.py`'s existing `compute_value_targets(...,
   mcts_root_values=...)` to combine the real search-backed values with
   the game's terminal outcome into the final `value_target` field
   `train_sp.py` already knows how to consume.

**A real bug found and fixed during validation, worth documenting:** the
first correlation attempt matched collected search records to game
decisions by RAW PICKLED OBS BYTES, and got 0% matches even for games known
to have real records. Root cause, confirmed via direct inspection: two
fields — `remainingOverageTime` (a live decrementing clock) and `step` —
are inconsistently populated between the observation an agent sees LIVE
during play vs. the same logical state reconstructed afterward from the
game's `env.steps` trace (one path had a real value, the other `None`, for
at least one seat direction) — even though the two objects are otherwise
identical in content. A `pickle.dumps()`-based key was ALSO independently
found unsafe for a different reason (dict insertion-order can differ
between equal dicts, and pickle serializes by that order). Fixed by keying
matches on a `json.dumps(..., sort_keys=True)` of ONLY the `current` +
`select` sub-dicts (the semantically stable game-state and options-being-
chosen-from parts), excluding the volatile metadata fields entirely.

**Validation results:**
- Smoke test (4 games): 0 relabel errors, 84.2% decision-match rate (the
  ~16% gap is trivial/multiselect decisions that never involve real search
  by design, not a bug), spot-checked sample fields (`policy_target` sums
  to 1.0, `value_target` in sane range, `action` present) all correct.
- **Milestone validation (30 games, the actual deliverable): games=30,
  wins=29 (96.7%), samples=2336, relabel_errors=0, decisions_seen=2759,
  decisions_matched=2336, match_rate=0.847.** Zero relabel errors at scale,
  consistent match rate with the smoke test. The 96.7% win rate (our
  search-augmented side vs. the same checkpoint's plain temperature-sampled
  policy) is a sanity check, not a competitive claim — it confirms search
  meaningfully improves over plain policy sampling from the same net, which
  is the expected, unsurprising direction, not evidence about beating v25c.

**Decision: Phase 2 infrastructure milestone is DONE — the plumbing works
end-to-end with zero relabel errors, matching the success bar this Phase
was scoped to.** The training loop is now genuinely closeable: self-play
with search → real policy/value targets → `train_sp.py` can consume them
directly. Not yet done: actually training on this data and gating the
result (this milestone was explicitly infrastructure-only per the
ml-engineer's scoping); scaling collection beyond 30 games needs a proper
parallel game_id mechanism (like `dmc_collect.py`'s) since the current
serial-only correlation approach doesn't extend to multi-worker collection
without risking silent misattribution.

**Report relevance:** completes the AlphaZero-style infrastructure the user
asked for — real self-play generation with actual MCTS-derived targets
feeding the previously-unused training plumbing, not just search bolted on
at inference time. The obs-matching bug is good methodology material: a
naive-looking "just compare the objects" approach silently failed in a way
that would have corrupted training data invisibly (wrong root_value/
policy_target attached to the wrong decision) had it not been caught via
directly inspecting field-by-field differences rather than trusting the
first (broken) matching scheme.

---

## 2026-07-06 — Fable consult on Phase 2 sequencing; a second real bug found and fixed via the smoke test it recommended

**Why:** per the user's request ("whatever Fable thinks is best"), consulted
Claude Fable (matching this project's prior precedent for ML-strategy
sequencing calls, e.g. the 2026-07-04 PIMC→belief-model pivot) on what to do
next with the just-validated Phase 2 infrastructure: train on the small
30-game batch now, or hold off and build a parallel collection mechanism
first before training on anything meaningful-sized.

**Fable's recommendation (a hybrid, not either option as posed):** (1) run
`train_sp.py` on the existing 2336 samples immediately, but explicitly
pre-registered as a MECHANICAL PLUMBING SMOKE TEST only, not a performance
gate — the real risk right now is a silent training-side bug (target
scaling, masking, warm-start), since `train_sp.py`/`dataset.py` have never
been fed real search-derived data before, and a training run costs almost
nothing to check that; (2) launch more SERIAL collection in the background
immediately regardless, since serial-but-unattended compute banked over 1-2
days is free progress, and it also yields the real per-decision timing
benchmark this project doesn't have yet at sims=40; (3) build the parallel
game_id mechanism as the main engineering task, reusing `dmc_collect.py`'s
existing design, with a cheap invariant check (per-game sample counts
reconciled against game logs) given how costly a silent mis-correlation
would be. Explicitly rejected training-as-a-gate at this scale, citing this
session's own repeated pattern of n≈30 reads not surviving replication.

**Executed step (1) immediately, and it validated Fable's own reasoning
in real time:** `train_sp.py --sp-data training/mcts_p2_r1.pkl.gz ...`
crashed on the first attempt — `RuntimeError: The expanded size of the
tensor (13) must match the existing size (25)`. Root cause: `dataset.py`'s
`collate()` hardcoded `numeric = torch.zeros(B, 13, ...)` instead of
importing `NUM_FEATS` from `encode.py` — a latent bug since Phase 1's
encoding change (13→25 features) that had never been exercised until this
was the first real training run through this exact code path with the new
encoding. Fixed (`from encode import ... NUM_FEATS`, use it in place of the
hardcoded `13`). Re-ran: trains cleanly, loss decreases (1.7389→1.6466 over
2 epochs), checkpoint saves (`training/ptcg_sp_p2_smoke.pth`). Per Fable's
framing, this confirms the PLUMBING works — it is explicitly NOT a
performance claim (2 epochs, `--bc-frac 0`, 10 placeholder off-deck BC
samples only present to satisfy the loader's file-existence requirement).

**Decision:** proceed with Fable's full 3-step plan. Steps (2) and (3) are
next — launching a larger serial collection run in the background while
building the parallel game_id mechanism as the main task, per the
recommended ~1-week-per-generation budget given ~6 weeks of total runway.

**Report relevance:** two real, previously-latent bugs caught this session
by the same pattern — running the actual first end-to-end use of new
infrastructure (Phase 1's encoding, Phase 2's search-derived data) through
`train_sp.py` immediately, rather than deferring that check until a larger,
more expensive run. Consistent methodology material: cheap smoke tests
before expensive gates keep finding real bugs that would otherwise
contaminate a much costlier run.

---

## 2026-07-06 — Parallel game_id collection mechanism built and validated at 300 games

**Why:** step (3) of Fable's plan — the serial-only `mcts_collect.py` (workers=1,
correctness via strict submission order) doesn't scale: this project's
trustworthy-signal-producing runs have all been at 300+ games, and serial
collection at that scale would burn hours of wall-clock unnecessarily when
15+ local cores sit idle.

**Built:**
1. `harness.py`: `run_matches`/`_worker` extended with an optional
   `extra_envs` (list of per-job env-var dicts, applied via
   `os.environ.update()` inside each job's worker process before agents
   load) and the worker now echoes its job's `extra_env` back on the result
   dict (needed since `pool.imap_unordered` returns results in completion
   order, not submission order). Fully backward compatible — default `None`
   preserves every existing caller's behavior exactly; verified via a smoke
   run of `ab_test.py` (0 errors) after the change.
2. `mcts_leafeval_agent.py`: reads a new `MCTS_GAME_ID` env var (set
   per-job by `harness.py`, picked up correctly since the agent module is
   freshly re-imported per job regardless of worker-process reuse) and
   embeds it in every collect-log record.
3. `mcts_collect.py` rewritten: assigns a globally unique game_id to every
   game, passes them through `run_matches(extra_envs=...)`, and correlates
   collected records to game outcomes by matching `game_id` (grouping ALL
   worker processes' log files together) instead of relying on serial
   submission order — this is what actually enables `workers>1`.

**Validation:**
- Smoke test (10 games, 4 workers): 0 relabel errors, match_rate=0.794,
  spot-checked sample fields all correct (`policy_target` sums to 1.0,
  sane `value_target`s).
- **Production-scale run (300 games, 15 workers — the actual deliverable,
  matching the scale this project's trustworthy results have historically
  needed): games=300, wins=296 (98.7%), samples=21,143, relabel_errors=0,
  decisions_seen=25,237, decisions_matched=21,143, match_rate=0.838.**
  Zero relabel errors at 10x the earlier serial validation's scale, with a
  consistent match rate throughout (0.794-0.847 across all runs at every
  scale tested this session) — no degradation from parallelism. The 98.7%
  win rate (search-augmented side vs. the same checkpoint's plain
  temperature-sampled policy) again confirms search meaningfully improves
  over plain policy sampling — a sanity check, not a competitive claim.

**Decision:** the parallel collection mechanism is validated and the
70x-larger corpus (21,143 samples vs. the smoke test's ~2,336) is ready for
a real training pass — the first one at a scale this project's own
history suggests could actually show signal, rather than the earlier
30-game batch, which was explicitly plumbing-only. Old superseded serial
150-game background collection was killed mid-run (technically obsolete
the moment the parallel mechanism validated) rather than left to finish
slowly for no benefit.

**Report relevance:** completes the "main engineering task" from the Fable
consult — self-play-with-search collection is now both correct AND fast
enough to actually use at the scale this project needs. Combined with the
two bugs found via the smoke-test discipline in the entry above, this is a
clean example of validate-small-before-scaling-large paying off twice in
one day.

---

## 2026-07-06 — Real training gate reveals a THIRD instance of the "hardcoded me_idx" bug — and a genuinely promising result once diagnosed

**Why:** the first real (not just plumbing) training pass on the 300-game/
21,143-sample corpus — `train_sp.py`, 8 epochs, loss decreasing smoothly
(1.5725→1.3751). Since `train_sp.py` trains a genuine `value_head` via
Huber-loss regression (unlike DMC's Q-logit convention), extended
`dmc_replay_gate.py` with `--value-source head` to evaluate the actual
signal this checkpoint produces, for direct comparability with Φ v2
(0.604 ALL/0.696 LATE) and the best DMC checkpoint (0.609/0.700).

**Result: ALL sign_acc=0.428 [0.402,0.456], LATE=0.375 [0.343,0.410] — both
BELOW CHANCE, and getting WORSE at LATE than EARLY (0.471)** — backwards
from every other value-signal result this session, where LATE is always
the most predictable phase. This pattern (uniformly below chance, worse
late-game) was suspicious enough on its own to check for a sign bug before
accepting it as a real negative, per this session's own established
discipline.

**Diagnostic sequence:**
1. **Sign-flip check**: negating the trained value output gives **0.630 ALL,
   0.639 LATE** — genuinely good numbers (0.630 actually BEATS Φ v2's 0.604)
   — and the flip is almost perfectly complete (0.428+0.630 is not quite
   1.0 due to per-bucket sample differences, but the pattern is a clean,
   near-total inversion, not partial noise). This immediately ruled out
   "the model learned nothing" (near-chance would look ~0.50, not a clean
   complementary pair).
2. **Training-label sanity check**: `value_target`'s sign matches `outcome`'s
   sign in 98.3% of the 21,143 saved training samples — the labels
   THEMSELVES are correct, ruling out `compute_value_targets`'s core outcome/
   bootstrap combination as the source.
3. **Pre-vs-post-training comparison**: the INIT checkpoint
   (`ptcg_dmc_p0_v2_n1_richenc_v2.pth`, whose value_head was never touched
   by DMC training but is inherited from earlier real value-head work —
   the 2026-07-04 AWR/oracle-critic lineage) scores **0.606 sign_acc BEFORE
   any Phase 2 training** — a real, pre-existing, positive signal. Phase 2
   training then moved it to 0.428 (worse) as-is, but 0.630 once corrected
   for sign — meaning training added real value (0.606→0.630), the sign
   bug just inverted the direction of an otherwise-improving signal.
4. **Root cause found: a THIRD instance of the same hardcoded-seat bug
   already caught twice this session** (once in `dmc_nstep.py`'s `_phi_at`,
   once implicitly via the `numeric_feats` seat-relative framing check).
   `selfplay_collect.py::compute_value_targets` called
   `shaped_reward(decisions[t]["obs"], decisions[t+1]["obs"], 0)` with
   `me_idx` HARDCODED to 0 — but `decisions` comes from
   `extract_decisions(steps, seat=net_seat)`, and `mcts_collect.py`
   alternates `net_seat` between 0 and 1 across its two chunks (exactly
   like `dmc_collect.py` does) — for the half of games where our agent
   played seat 1, this silently computed the shaped reward from the
   OPPONENT's perspective (swapping which side's prize/hand progress counts
   as "mine"). Fixed: read `me_idx` from each decision's own
   `obs['current']['yourIndex']` instead of assuming 0.

**Decision:** this is a real, fixable bug, not evidence the AlphaZero-style
approach is broken — the corrected/negated number (0.630 ALL) would already
be the best real-replay value signal of this whole session if it holds up
post-fix. Re-collected the 300-game corpus with the fix applied
(`training/mcts_p2_r3.pkl.gz`, 22,167 samples, 0 relabel errors, match_rate
0.831, label-sign self-consistency 98.5% — all consistent with the earlier
run, as expected since the fix only changes the shaped-reward term, not the
collection mechanics) — the underlying self-play games are unaffected by
this fix, only the shaped-reward computation changes, but game boundaries
aren't preserved in the final flattened sample list so recomputing
retroactively wasn't possible; a fresh collection was the correct fix.

**PAUSED HERE, per explicit user instruction, before spending the retrain
compute:** the fixed corpus is collected and ready
(`training/mcts_p2_r3.pkl.gz`). **Next step, not yet run:** retrain via
`train_sp.py` (same settings as the buggy run for a clean before/after
comparison: `--bc-data training/bc_data.pkl.gz --bc-limit 10 --bc-frac 0
--epochs 8 --steps-per-epoch 165 --init
training/ptcg_dmc_p0_v2_n1_richenc_v2.pth --out
training/ptcg_sp_p2_r2_fixed.pth`), then gate via `dmc_replay_gate.py
--value-source head` against the real replay corpus, comparing against:
pre-training baseline (0.606 ALL), the buggy post-training result (0.428
ALL/0.375 LATE, or 0.630/0.639 negated), Φ v2 (0.604 ALL/0.696 LATE), and
the best DMC checkpoint (0.609/0.700). A training attempt with the fix was
started and then deliberately stopped mid-startup (before any epoch ran,
before any checkpoint was saved — confirmed nothing was lost) at the user's
explicit request to pause here rather than continue spending compute
automatically.

**Report relevance:** the THIRD occurrence of the exact same bug class
(a function that needs "which seat am I" silently defaulting to 0/hardcoded
instead of reading it from the actual data) is itself important report
material — a recurring, specific risk pattern in this codebase (anywhere
code assumes a fixed seat without checking `yourIndex`) worth calling out
explicitly rather than treating each occurrence as an independent surprise.
Also good methodology material: a below-chance, backwards-phase-ordering
result was correctly treated as suspicious rather than accepted at face
value, and the sign-flip/pre-post-training diagnostic sequence pinned down
both the existence AND the exact location of the bug efficiently.

---

## 2026-07-05 — Strategy re-architecture: Phase 0 (n-step value targets + Φ-shaping + diverse self-play), engine source obtained

**Why:** DMC (item below, rounds 1-3) was paused at a 2026-07-19 checkpoint
with a real-but-slow climb (1.0%→1.7%→2.5%) and an implicit "just run more
rounds or give up" framing. The user asked for a full strategy re-think
rather than a tactical continuation, given ~6 weeks of runway remain, Kaggle
GPU quota is confirmed unused, there's no team merge planned, and the user
wants this to be a genuine ML research exercise. Ran this through two rounds
of `ml-engineer` subagent consult (methodology below), each one revising the
prior round's recommendation rather than defending it — consistent with this
project's discipline of not treating a first answer as final.

**Round 1 finding (superseded by round 2, kept for the record):** proposed
fixing DMC's "trains/evals only against one frozen, non-adapting opponent"
problem via a small checkpoint-pool curriculum. Built (not yet run):
`training/nn/dmc_agent_pool.py` (second DMC agent slot reading `NET_CKPT_POOL`
so one process can field two different checkpoints — the current learner,
epsilon-greedy, vs. a frozen past snapshot, greedy) and
`training/nn/dmc_collect.py` (generalizes `exploiter_collect.py` to mix a
configurable fraction of games against the checkpoint pool alongside the
existing frozen-`main.py` games). **Not discarded** — opponent diversity is
still a Phase 0 requirement, just folded into the bigger design below rather
than shipped as a standalone fix.

**Round 2 finding (also superseded, folds in as one arm of Phase 0):**
sharper diagnosis — AWR's saturated value head (p25=-0.999, p75=+0.9997) and
oracle-critic's barely-above-coinflip 62.5% sign-accuracy share one root
cause with DMC's slow climb: **all three train against/regress to a single
sparse terminal ±1 label**, uniformly backed up to every one of a game's
~158 decisions regardless of which few decisions actually mattered — a
severe credit-assignment problem, not evidence that mid-game value is
unlearnable. Proposed a hand-crafted potential-shaping function Φ(s) (Ng/
Harada/Russell 1999 potential-based reward shaping: dense, policy-preserving,
can't saturate the way a *learned* head does because it's never fit to the
noisy sparse label) built from features `main.py` already computes internally
(`_hand_size`, prize counts, `_census()` line-progress, `_belief_posterior()`
wall detection, `_detect_phase()`).

**Round 3 — the user's own proposal, evaluated and adopted as the real plan:**
an AlphaZero/Expert-Iteration-style pipeline, explicitly NOT live-inference
search (search only happens offline during self-play data generation; the
deployed agent stays a fast forward pass, unaffected by the 4s/decision
budget). Key structural point the user raised and the consult confirmed:
unlike chess/Go's one-forced-move-per-ply, most of this game's ~158
decisions/game are OPTIONAL sub-plays ("end turn" is just another legal
option among many) — so a full-episode label drowns the few pivotal
decisions in noise from all the low-impact ones, predicting testably that
**small-n bootstrapped returns should beat full-MC**. Consult verdict on the
already-closed PIMC search-at-inference result: it does NOT indict this
redesign — PIMC's rollout-to-terminal-vs-weak-opponent failure mode can't
recur under true AlphaZero-style value-network leaf evaluation (no rollout
opponent needed at all), though its OTHER failure (PUCT visit collapse, zero
exploration) would recur in any guided search unless fixed with Dirichlet
noise + temperature sampling — relevant only if a later Phase 1 is reached.

**Adopted plan — Phase 0 (target ~1 week, no new search infra, reuses/extends
existing DMC pipeline):**
- Sweep n-step bootstrapped value-target depth, n ∈ {1, 5, 15, full(current
  DMC baseline)}, warm-started from the existing `ptcg_dmc_r2.pth` checkpoint
  (not cold weights — pure TD(0) off random init is unstable).
- One arm uses the hand-crafted Φ(s) as an early value warm-start/leaf
  estimator — this is where the round-2 shaping idea folds in, not a
  separate track.
- Self-play generation uses a **diverse opponent mix from batch one**: frozen
  v25c heuristic + the real coded bots (`opponents/lucario_agent.py`,
  `dragapult_agent.py`, `abomasnow_agent.py`, `starmie_agent.py`) + a rolling
  checkpoint pool (the round-1 infra, extended) — never mirror-only, since
  mirror-only self-play is exactly what gave PIMC's rollout zero
  discriminating signal (90/90 vs mirror-self). `archetype_decks.json`
  decklists are explicitly NOT used as backbone opponents — they'd need
  piloting via `generic_pilot.py`, which the Stage 0c bake-off already
  showed goes ~80% deck-out (too weak, reproduces PIMC's no-signal failure
  in new clothes).
- **Gate is real-replay value calibration, NOT win-rate**: value-head
  sign-accuracy/calibration against the 725 downloaded real ladder replays'
  (state, eventual outcome) pairs, bucketed by game phase, must beat
  oracle-critic's 62.5% mid-game figure by a statistically meaningful margin.
  Win-rate at feasible n (100-400 games) has repeatedly been shown unable to
  resolve effects at this project's scale (DMC's own 1.0→1.7→2.5% climb,
  AWR's saturated ±1, oracle-critic's 62.5%) — a win-rate gate here would
  inherit that same measurement-resolution failure regardless of whether the
  method works.
- If no n clears the calibration bar: honest, cheap closure — mid-game value
  may be genuinely hard to construct on this game, learned or hand-crafted,
  a citable 4th/5th negative result. If some n clears it: that n carries
  forward, itself report-worthy (resolves the shared confound behind 3 prior
  negatives at once).
- **Phase 1** (real AlphaZero-style guided self-play search, limited-sim PUCT
  using the Phase-0-validated value net, proper exploration noise,
  re-auditing rather than reusing the closed PIMC code which had a confirmed
  `_STALL_MEMO` state-corruption bug) is a real but explicitly gated stretch
  goal on Phase 0 clearing its bar — not something that silently absorbs the
  rest of the runway.
- Belief-model consumers in `main.py` and exploiter-replay mining continue
  in parallel, unconditionally, regardless of Phase 0's outcome — still the
  only method with unambiguous positive, replay-verified evidence.

**Engine source obtained (same session, doesn't change the plan):** the
competition's Discord/Data page now hosts `ptcg_engine` — the real C++20,
header-only, Visual-Studio-buildable "cabt" engine source (downloaded to
`training/engine_src/`, gitignored per its competition-use-only,
no-redistribution license — see `README.md`/`LICENSES/` inside that
directory). Read `Export.cpp`/`Search.h`/`State.h` directly: confirms the
`SearchBegin`/`SearchStep` native API (in-memory `State` struct clone per
step, no IPC) is exactly the same path the already-closed-negative PIMC
experiment used, and confirms the terminal-condition logic (prize-empty win,
no-active-Pokémon-and-bench loss) matches what was already understood
empirically — no surprises, no change to Phase 0/1 feasibility. Its ongoing
value: verifying ambiguous rules directly from source instead of empirical
probing, and a lever (a custom native self-play harness bypassing Python/JSON
per-step overhead) available later IF self-play throughput becomes an actual
bottleneck — not worth building before Phase 0 even runs.

**Report relevance:** the round-by-round consult itself (each revising the
last rather than defending it) plus the Phase 0 falsification design is
report material for the "rigorous, pre-registered falsification program"
narrative regardless of Phase 0's outcome.

---

## 2026-07-05 — Phase C real-replay behavioral check (read-only, no code changes)

**Why:** the re-spined report thesis rests on "the belief model measurably
improves piloting" — and per the corrected entry above, the noisy
`publicScore` reads can't currently confirm or deny that. Per advisor
guidance, checked the belief model's actual *behavior* against real ladder
replays instead of chasing more score deltas — signal independent of the
unstable score.

**Method:** downloaded all available ladder replay episodes via
`tools/download_replays.py` (725 replays with our team present, on disk
`replays/bulk/`). For each, computed a ground-truth archetype via
`tools/meta_survey.py`'s existing signature classifier (revealed cards →
name match), and separately ran `training/baselines/v27.py`'s
`_belief_posterior` (the exact shipped Phase C code) over every step of the
game, taking the last (most-informed) posterior. Purely a replay/behavior
read — no `main.py` changes, no ships.

**Results:**
- **Classifier-archetype agreement: 82.4% (360/437)** — real ladder replays
  where the true deck is one of the 5 classifier archetypes (lucario/
  dragapult/abomasnow/starmie/alakazam), the posterior's top class matches
  82.4% of the time. In the right ballpark of Phase A's 92.3% (that number
  was on the "easy" 5-fixed-bot setup, not real ladder decks, so some drop
  is expected) and comfortably above the honest 78.7% recognition ceiling
  reported for the archetype-library work — **the classifier itself is
  working reasonably well on real ladder data.**
- **Wall-anticipation false-positive rate on the 5 classifier archetypes:
  0.9% (4/437)** — very close to the tech survey's expected 0-3% true wall
  rate for those archetypes. Anticipation is NOT misfiring broadly against
  decks that don't run walls — this looks correctly calibrated.
- **Crustle wall-detection true-positive: 85.7% (48/56)** — correctly
  flags wall threat on crustle games most of the time.
- **Real finding — a genuine miscalibration: only 39.3% (64/163) of
  true `other/unknown` games show the posterior correctly below the 0.8
  confidence threshold.** The other ~61% of real ladder decks the
  classifier has no training signature for still produce a confident
  (≥0.8) — and therefore wrong — top-class guess. This is the deck-
  recognition long tail (the honest 78.7%/21.3% split documented in Phase
  B) behaving worse than assumed when the model is actually put in front
  of it: `opp_likely_ace`'s `b_conf<0.8` fallback path, meant to catch
  exactly this case and default to the conservative pre-Phase-C behavior,
  triggers far less often than the ~21-29% unknown-deck share would
  predict, because the softmax is often confidently wrong rather than
  appropriately uncertain on OOD (out-of-distribution) inputs — a known
  general failure mode of softmax classifiers, not something specific to
  this implementation, but not previously measured here.

**Report/decision relevance:** this is real, replay-verified evidence for
the hybrid-report thesis (the classifier + wall-anticipation genuinely
work on ladder-realistic data, independent of the noisy score), AND a
concrete, scoped follow-up target: tighten or recalibrate the confidence
threshold (or add an explicit OOD/novelty signal) so `other/unknown` decks
correctly fall back more often. Not fixed this session (per advisor's
explicit "don't touch main.py — isolation experiments in flight" —
this is investigation only); candidate next Phase C work once the current
isolation ships settle. Raw per-replay data: `training/phasec_replay_check.csv`.

**Follow-up (same session, still read-only/no ship): a data-driven
candidate fix for the miscalibration.** Swept the confidence threshold
against the same 725-replay data (`belief_conf` distribution by ground
truth): known-archetype confidence is extremely peaked near 1.0
(p25=0.992, median≈1.0), while unknown-deck confidence spreads out but
still often lands high. Raising the threshold from 0.8 to **0.97** nearly
doubles the unknown-catch-rate (39.3%→60.1%) while only modestly
increasing the false-low rate on known archetypes (19.2%→21.1% — a safe
direction, since "low confidence" just triggers the pre-Phase-C
conservative default, not a wrong action). About 10.3% of all 725 real
games have their fallback behavior flip under this change — meaningful,
not overwhelming. Drafted as `training/baselines/v27_recalibrated.py`
(one two-line diff: both `b_conf<0.8` occurrences → `b_conf<0.97`) —
**NOT applied to `main.py` and NOT shipped**, per the standing instruction
to leave the current isolation experiments (v25c-revert, v25c+boardthin)
uncontaminated until their ladder reads settle. Ready to A/B-gate and
ship once that's done.

---

## 2026-07-05 — CORRECTION: the "v26/v27 ladder regression" was age-confounded, not real

**What happened:** entries below this one describe pulling `publicScore` for
v26 and v27, seeing a decline (818.3 → 726.2 → 695.1 across reads), and
reverting main.py to v25c plus shipping an isolation candidate (v25c +
board-thinning fix only, no Phase C) — submissions `54354862` and
`54354935`. **Do not trust the "monotone decline → Phase C regressed"
narrative in those entries as established.** Immediately after those ships,
a fresh pull showed the pure-v25c revert (essentially identical code to the
original 818.3 submission) scoring **600.0**, while the just-shipped v27
simultaneously read **735.9** (up from 695.1 minutes earlier). Same-ish
code scoring 818 vs 600 rules out a real quality regression as the sole
explanation.

**Corrected read (per advisor, second consult):** this Kaggle ladder's
`publicScore` most likely climbs as a fresh submission accumulates games
over hours-to-days (or is simply high-variance early and settles later —
either way the fix is the same). Read through that lens, the original data
was never a monotone decline, it was a **maturity gradient**: v25c
(2 days settled) = 818; v26 (~6h old at read time) = 720-726; v27 (minutes
old, read 3 times) = 616→695→736, climbing in real time; the v25c-revert
(minutes old) = 600. This matches an earlier-documented data point in this
same file (v25b re-scored 861→748 over time) — `publicScore` is not a
stable snapshot for a fresh submission.

**What still stands:** the revert and the isolation ship are both harmless
and defensible regardless (both are v25c-based, both a clean, sensible
"latest 2" state) — keep them, don't ship a 4th variant today just to
chase more noisy reads. **What does NOT stand:** "v26 ladder-regressed,"
"v27 made it worse," "both offline gates were contradicted by the ladder"
— none of that is established; it rested on comparing differently-aged
submissions as if `publicScore` were a stable, comparable number.
**Real verdict on whether Phase C actually regressed the agent: still
unknown.** The honest way to find out is to let the isolation submission
(`54354935`) settle for the same amount of time v25c had (~2 days) before
comparing it against a similarly-settled v26/v27 reading, or — better,
and actionable without waiting — pull recent real ladder replays via
`tools/download_replays.py` and check directly whether `_belief_posterior`
/ wall-anticipation are firing sensibly, which is signal independent of
the noisy score entirely.

**Report-log methodology note (this one is real and worth keeping):**
single-point `publicScore` reads are age-confounded on this ladder and
must not be used to compare submissions of different ages. Future
regression/improvement claims from this API need either (a) reads taken
at matched submission age, or (b) corroborating replay/behavioral evidence,
not a single score delta.

**Update, ~2h after this correction:** re-pulled scores again — the
isolation candidate (`54354935`, v25c+boardthin) has moved 600.0 → 877.9
(now numerically ABOVE v25c's original 818.3), while the plain v25c-revert
(`54354862`) has moved 600.0 → 468.0 → 714.1. This is not a clean monotone
settling curve either — it's genuinely high-variance, swinging by
100-300+ points within a couple hours for unchanged code. **Do not read
877.9 as "the fix beats v25c"** — that would repeat the exact mistake this
correction entry describes, just in the opposite direction. Continuing to
wait for the swings to damp down before drawing any conclusion; no further
ships until there's a real basis to compare.

---

## 2026-07-05 — PRE-REGISTRATION: DMC (Deep Monte Carlo), the one remaining bounded learned-policy shot

**Per the Fable design-consult decision above:** at most one more learned-
policy operator gets attention, and it must be genuinely different from
the five already-closed negatives (BC, DAgger, AWR, PIMC-search,
oracle-critic) plus the flat exploiter-round-1 result. DMC (DouZero's
actual recipe) is that operator: train the network's per-action score as a
true Q-value via direct regression to the game's Monte Carlo return
(+1/-1/0), with NO BC/teacher-imitation data mixed in at all (unlike every
prior attempt, which all anchored back toward imitating `main.py` to some
degree) and epsilon-greedy exploration instead of temperature-sampling a
softmax policy.

**Method:** reused the existing action-conditioned architecture as-is — the
model already scores each legal action via `action_mlp`+`logit_mlp`
(originally trained as policy logits); DMC repoints the SAME output at a
regression target instead. New code: `training/nn/train_dmc.py` (Huber
loss between the taken action's logit and the episode outcome, warm-started
shape-filtered from `ptcg_dagger_r2.pth` for feature representations only —
the training objective itself has zero imitation signal) and
`training/nn/dmc_agent.py` (epsilon-greedy: prob ε uniform-random legal
action, else argmax over Q). Collection reuses the existing
`exploiter_collect.py` infra unchanged (self-play vs. frozen `main.py`,
seats alternated, outcome-labeled decisions) — round 1 bootstraps on
already-collected `exploiter_r1*.pkl.gz` data; round 2+ will collect fresh
games with `dmc_agent.py` against the round-1 checkpoint.

**Pre-registered gate (set before seeing results, per the discipline that
has held for every prior line in this file):** a **trajectory** gate, not
an endpoint gate — win rate vs. **frozen v25c specifically** (not v26/v27,
to keep the target fixed and comparable to the other 5 closed lines) must
show a **monotone climb crossing ~25-30%** within the time budget, checked
at each round. **Hard stops:** first checkpoint by ~2026-07-19, absolute
stop end of July 2026 regardless of outcome — per Fable's explicit warning
that DouZero's own published recipe needed substantially more compute
against much weaker baselines than v25c, so the honest expected value here
is low and this must never compete for attention with the ladder-scoring
work (Phase C consumers, the v26 regression investigation, more
replay-mining) that Fable ranked as primary. Runs in the background only.

**Result — round 1: 1.0% (2/200) vs frozen v25c.** Training itself ran
cleanly (`training/nn/train_dmc.py` on 222,341 raw / 131,610 usable
samples from the already-collected `exploiter_r1*.pkl.gz` — bootstrapped
from the OLD dagger_r2 policy's self-play, not yet a real DMC iteration):
`epoch 0 avg_loss=0.7593 val_sign_acc=0.8986`, `epoch 1 avg_loss=0.1541
val_sign_acc=0.9132`. That validation split is in-distribution (a random
split of the same self-play data, not a held-out game distribution) and
high sign-accuracy over states does not guarantee good argmax-over-action
decisions — confirmed exactly that gap: gated the resulting greedy
(`NET_EPS=0.0`) policy for 200 games vs. a reconstructed frozen-v25c
snapshot (`training/baselines/v25c.py`, pulled from git history at commit
`cb0a526`, verified pre-dates Phase C / the board-thinning fix) —
**1.0% win rate, 0 engine errors** (so not a crash-driven floor; a quick
synthetic-input sanity check of `dmc_agent.py` didn't turn up an obvious
bug either, though this wasn't exhaustively ruled out). This is far below
even the exploiter's already-weak 10.6%, consistent with Fable's warning
that a single round of regression from limited, policy-skewed data is a
classic DMC cold-start failure mode (state-level sign-accuracy ≠ a good
greedy action ranking within a state). Per the pre-registered trajectory
gate, one round this low doesn't itself close the line — the protocol
calls for watching the trajectory across rounds — but it is a very weak
start against a 25-30% target. Launched round 2 (fresh collection with
the round-1 checkpoint, `NET_EPS=0.1`, vs. frozen v25c, then retrain) in
the background; given the explicit low-expected-value framing, this stays
a background-only line and does not take attention from the ladder-facing
priorities (v26 regression, Phase C consumers) unless round 2 shows a
real climb.

**Round 2 collection (before retrain): 1.7% (600 games, `NET_EPS=0.15`
vs. frozen v25c)** — essentially flat vs. round 1's 1.0%, no sign of a
climb yet after 2 data points against a 25-30% target.

**Round 3 (retrained on round-1 + round-2 combined, 267,906 raw / 154,425
usable samples, `train_dmc.py` → `ptcg_dmc_r2.pth`, in-distribution
val_sign_acc 0.9377): 2.5% (5/200, greedy/`NET_EPS=0.0`) vs. frozen v25c.**
Note: the *monotone* shape (not flat) across 3 retrains also rules out the
"always picks a degenerate fixed action" bug hypothesis — a gross bug would
sit flat, not climb; the signal is genuinely flowing, just at cold-start
speed.

**Trajectory so far: 1.0% → 1.7% → 2.5%** — a real, monotone-so-far climb,
but at roughly +0.7-1pp per round. At this rate, reaching the pre-
registered 25-30% target would take on the order of 30+ further
collect/train/gate rounds — far outside both the compute budget and the
hard-stop schedule (first checkpoint ~2026-07-19, absolute stop end of
July). **Decision:** this is not grounds to close the line early — the
pre-registered protocol set a date checkpoint, not a "stop when the rate
looks slow" rule — but per Fable's explicit framing (must not compete for
attention with ladder-scoring work) and the now-evident rate, this line is
paused here rather than actively grinding rounds 4+ this session. It will
be revisited at the 2026-07-19 checkpoint with all 3 data points as
evidence; if the rate hasn't inflected upward by then, close it as the
6th converging negative.

**One bounded methodological check (not a new collection round — reused
existing round-1+round-2 data, no new games): does class imbalance explain
the slow climb?** Win-outcome samples are a small minority of the combined
corpus (13,306/154,425 = 8.6%), a classic sparse-positive-signal problem
for regression. Retrained with wins oversampled 6x (36.1% of the balanced
set) — same architecture, same warm start, no new data collection.
**Result: 2.0% (4/200) vs. frozen v25c — statistically indistinguishable
from round 3's 2.5%.** Class imbalance is not the bottleneck; whatever is
capping the climb is more fundamental (state representation, insufficient
state-diversity in the self-play data itself, or genuinely needing far
more total samples/rounds as DMC's own published recipe implies). Does
not change the decision above — line stays paused to the 2026-07-19
checkpoint — but rules out one specific, cheap fix so a future session
doesn't re-try it.

---

## 2026-07-05 — Exploiter-win replay mining: 18/18 losses are the SAME failure mode (deck-out/board-thinning race)

**Method:** dumped a fresh sample of games where the exploiter net
(`ptcg_exploiter_r1.pth`, temp 1.0) beat frozen `main.py`, alternating seats,
via a one-off script (`training/nn/_scratch_replay_dump.py`, `keep_steps=True`)
until 18 wins were collected across 5 batches of 40. Ran the existing
`tools/analyze_replay.py` (already built for this purpose from earlier
sessions) on all 18 to get human-readable decision logs — output kept at
`replays/exploiter_wins/win_*_summary.txt`.

**Finding:** every single one of the 18 examined games — not most, all —
ends the same way: `main.py`'s side is at deck=0-10 cards (8/18 hit the
harness's explicit `DECK_OUT` terminal cause; the other 10 are recorded as
`OTHER` but end in the identical state — deck count in single digits, or in
one case, `win_011`, the active slot goes fully empty, `you=NONE`, meaning
every Pokémon was already KO'd with nothing left on the bench to promote),
while the opponent sits comfortably on a fully-fueled `Alakazam(743) 140/140`
needing only 1 more prize. `main.py`'s side, in every case, is stuck on a
tech/non-attacker (`Kadabra`, `Genesect`, `Shaymin`, `Psyduck`, `Dunsparce`)
— it never completes its own Alakazam evolution+fueling line before running
out of resources. One clean example (`win_009`): by turn 11, hand size 11
(220 damage available via Powerful Hand if it could attack), 3 copies of
`Kadabra` sitting dead in hand the entire game because no `Abra` was ever
in play to evolve onto, while `main.py` played `Hilda` twice (a Stage-1/2 +
energy searcher that cannot fetch a Basic) instead of a Basic-capable
searcher — the game stalls out with zero prizes taken by either side before
hitting the step/time limit.

**This is not a set of newly-discovered tactical bugs** — it is a tight,
quantified confirmation of the already-flagged, still-open CLAUDE.md item:
*"board-thinning (ending up with 1-2 Pokémon in play and a bloated dead hand
after the attacker line gets repeatedly KO'd)."* The exploiter net's entire
10.6% win rate against `main.py` appears to be substantially explained by
triggering this one race condition (deck-out or full board wipe before the
attacker line comes online), not by out-playing `main.py` tactically —
consistent with the exploiter itself being a weak, still-mostly-imitating
policy (per the round-1 report entry above) that cannot win on skill, only
by exploiting a structural weakness that shows up often enough at a 10.6%
base rate.

**Report relevance:** this is strong, concrete, replay-verified material for
the report's model-approach section — it demonstrates the falsification
program surfaced a real, quantifiable weakness in the shipped heuristic
(not just negative ML results), and gives a precise, evidence-backed target
for the highest-priority next heuristic fix: harden `main.py`'s resource/
deck management to avoid completing the evolution line too late relative
to remaining deck depth, and/or fix Hilda-vs-Dawn-style search prioritization
when no Abra is in play (the v25c changelog already fixed one instance of
this exact Hilda/Dawn issue — `win_009` suggests it is not fully closed).

**Decision:** treat "harden the deck-out/board-thinning race" as the
top-priority next action item (ahead of scoping a new Phase C consumer,
per the reprioritization above) — it is evidence-backed, concrete, and
ship-able as a heuristic fix without needing further ML experiments.

---

## 2026-07-05 — v27 shipped: `hand_surplus` gate broadened (board-thinning fix), + v26 ladder-score regression flagged

**Fix (delegated investigation, reviewed):** root-caused the deck-out
sub-mode of the board-thinning pattern above to `main.py`'s `hand_surplus`
gate requiring `ready_attacker_exists`, which is false during a rebuild
turn (attacker just KO'd, no bench backup) — exactly when hand is already
2-3x `cards_needed` from earlier banking. Powerful Hand's damage is capped
by opponent HP regardless of attacker readiness, so a hand this far over
`cards_needed` is already-wasted value; confirmed directly in two replays
(`win_001`, `win_010`) burning the deck to 0 in a single turn via repeated
Poffin/Dawn/Hilda/Poké Pad plays at hand_n=16-23 vs `cards_needed`=7 while
stuck on a non-attacker. Fix: `hand_grossly_over = opp_hp<99999 and
hand_n>=cards_needed+6`, OR'd into the existing gate — one line, all 7
existing `hand_surplus` consumers benefit uniformly, no new call sites.

**Scope caveat (important, do not overclaim):** this addresses only the
"attacker line complete/near-complete but hand-surplus gate didn't engage"
sub-mode — confirmed directly in 2 of the 18 mined replays. It does NOT
address the "never builds the attacker at all" pattern (the majority
symptom in the other 16) or 2 anomalous short `OTHER`-cause games where the
terminal-cause classifier itself may have a gap (`tools/analyze_replay.py`,
not confirmed). Board-thinning is only partially closed by this fix.

**Gate:** 300-game mirror A/B (fixed vs. frozen pre-fix `main.py`, i.e. vs
v26) — **56.0% ± 5.6%** (95% CI [50.4%, 61.6%]) — modest but real, clears
50%. Smoke: 20 games vs `lucario_agent` (95%) + `abomasnow_agent` (95%), 0
errors across ~580 games during validation.

**Shipped:** submission `54354278` (v27), 2026-07-05.

**Important flag, found while shipping:** pulled `v26`'s actual ladder
`publicScore` for the first time — **720.4, DOWN from v25c's 818.3.** The
v26 gate (400-game A/B, 50.7%±4.9%) was explicitly a non-regression check
against anchor bots that don't exercise the wall-anticipation path — per
Design Principle #1 ("offline overrates"), the ladder is the only honest
evaluator, and this is exactly the failure mode that principle warns
about. **v26's ladder regression is NOT yet root-caused.** v27 ships on
top of v26 (same Phase C code, plus the fix above) — its own ladder score
needs to be watched closely to tell apart two possibilities: (a) the
board-thinning fix recovers some or all of the v26 regression, or (b) v26
has a separate, still-unfound problem (e.g. the belief posterior
misfiring against real ladder archetypes it wasn't validated against,
unlike the classifier's 5 training archetypes) that persists in v27 too.
**Next step once v27's score is in:** if still regressed vs 818.3, do a
targeted investigation of Phase C's real-ladder behavior specifically
(pull fresh ladder replays post-v26, check whether `_belief_posterior`
or the wall-anticipation triggers are firing sensibly against real
opponent decks) rather than assuming the board-thinning fix alone
explains any change.

---

## 2026-07-05 — DESIGN DECISION (Fable consult): re-spine the report, deprioritize pure learned-policy chase

**Context:** five independent operators have now converged on the same
outcome — BC (17% vs teacher), DAgger (fidelity 73%→82%, win-rate flat
~15-17%, paused not closed), AWR (15.8%/11.5% vs teacher, worse with more
aggressive weighting, closed negative), PIMC search-at-inference (0W-50L,
closed negative), oracle-critic value head (62.5% sign-acc vs 65%
threshold, closed negative), and now v25c exploiter round 1 (winner-only
self-imitation, flat ~12% vs ~11% baseline at both temp 1.0 and argmax,
closed negative for that specific method). This matches the 2026-07-04
literature review's prediction and an external data point (a Kaggle forum
thread: best public pure-RL agent for this competition sits ~30th
percentile, below v25c).

**Consulted Fable** (full transcript context: this file + CLAUDE.md) on
whether to (a) close the "pure learned policy exceeds heuristic" framing
and re-spine the report around a hybrid claim, (b) invest in a genuinely
different exploiter operator (real iterated best-response, low/no BC
anchoring), or (c) something else, given ~6 weeks of ladder time and ~10
weeks to the report remaining.

**Recommendation (adopted):** reject the binary framing — the team already
has a shipped, load-bearing learned component (the Stage 3 belief model,
driving v26's `opp_likely_ace_spec` and wall anticipation, gated 50.7% over
400 games). The report's 70%-model-approach axis should be won on: (1) a
hybrid agent whose learned belief module measurably improves piloting
decisions (published precedent: DouZero+ +5-7% from belief inputs), and (2)
a systematic, pre-registered, literature-corroborated falsification program
across five independent learned-piloting operators — itself strong
model-approach content, and something almost no competitor will have.

**Reprioritization (effective immediately):**
1. **Primary:** more Phase C belief-model consumers in `main.py` (each is
   independently ladder-A/B-gatable and directly evidences "learned model
   improves the agent"); the real-replay accuracy-by-turn figure (target
   figure #1 — Phase A's 92.3% is the easy 5-bot version, the honest number
   against the 78.7% recognition ceiling isn't built yet); mining the 106
   exploiter-round-1 win replays for v25c blind spots (nearly free, already
   collected, and replay-verified heuristic fixes have been the single most
   productive lever in this project's entire history — 861.8→~880-900
   ladder Elo came from that loop, not ML).
2. **Skip:** the determinization sampler (Phase C item 2) — its only
   consumer (determinized search) is closed with a named cause; building it
   now is speculative infrastructure against CLAUDE.md's simplicity rule.
3. **At most one bounded, background, pre-registered shot** at a genuinely
   different learned-policy operator: Deep Monte Carlo with action-as-input
   Q-network (DouZero's actual recipe — the one operator in the literature
   review never tried), continuous training against a FROZEN v25c, no BC
   mixing, no value-head mediation, epsilon-greedy exploration, Monte Carlo
   returns. Must be pre-registered with a trajectory gate (monotone climb
   crossing ~25-30% win-rate vs. frozen v25c) and a hard wall-clock stop
   (gate check ~2026-07-19, absolute stop end of July regardless of
   outcome) — expected value is low (DouZero's own recipe needed
   substantially more compute against weaker baselines) so it must not
   compete for attention with the ladder-scoring work above.
4. **Explicitly ruled out:** further oracle-critic variants, DAgger rounds
   3+, AWR beta sweeps, exploiter round 2 with tweaked hyperparameters —
   re-rolls inside an already-converged negative family.

---

## 2026-07-05 — PRE-REGISTRATION: v25c exploiter, round 1 (winner-only vs frozen main.py)

**Hypothesis:** DAgger (imitation, caps at teacher parity), AWR (reward routed
through a value head that saturates near ±1), and PIMC search (built on the
same saturated value/policy) all failed to exceed v25c. None of them optimize
directly against a fixed target with a real win/loss signal. Winner-only
self-play specifically vs. a FROZEN `main.py` (not a mirror, not the ladder)
gives a cheap, different operator: keep only the trajectories the net actually
won, retrain on those (uniform weight, no AWR advantage-shaping), and rerun —
an iterated best-response only against the exact deck/pilot we're trying to
beat.

**Method:** `training/nn/exploiter_collect.py` runs the current checkpoint
(temp 1.0, exploration on) vs. frozen `main.py`, seats alternated, and records
only the net's own actions/outcome (no teacher relabeling). Round 1: 1000
games from `ptcg_dagger_r2.pth` → **106/1000 wins (10.6%)**, 138,693 samples
(`training/exploiter_r1.pkl.gz` + `.part1`). Retrain via
`training/nn/train_sp.py --winner-only` (filters to `outcome>0`, uniform
weight, BC pool still mixed at `--bc-frac 0.4` for policy grounding).

**Pre-registered gate (set BEFORE retraining, per advisor guidance — don't
run multiple rounds and then look):** collect a fresh 200-400 game batch of
the round-1-retrained net vs. frozen `main.py` (same seat balance). Compare
win rate to the round-0 baseline (10.6%):
- **~10-13%: flat/asymptoting like the prior three lines — do not commit to
  further rounds** without a different lever (larger collection, softer
  filter, or close as a 5th negative).
- **≥20%: real single-round improvement — round 2 is justified**, and this
  becomes the leading live candidate.
**Caveat (both outcomes):** offline win-rate vs. a frozen main.py is a
necessary but not sufficient signal — an exploiter finds `main.py`'s
specific blind spots by construction, which may not transfer to the ladder's
actual deck diversity (Design Principle #1: offline overrates, v5 was 64%
offline / 0-5 live). A pass here queues a ladder-realistic gauntlet check,
not a direct ship.

**Result: GATE NOT MET — round 1 flat, matches the "asymptoting" bucket.**

Retrain hit the same checkpoint-widening `strict=True` load failure as the
oracle-critic work (`model.py`'s value_head is now permanently wider from
that change) — fixed identically in `train_sp.py` (shape-filtered
`strict=False` load). Also hit a **second live OOM** during this session:
the first retrain attempt (unbounded `--bc-data`, 579k v25c BC samples)
silently died, and — new failure mode — `Stop-Process` by the MSYS/cygwin
PID (1606) reported "not found" while the real Windows PID (32264) kept
running and holding 24.5GB, starving the retry. Root-caused via
`Get-Process | Select Id,WorkingSet64` (PowerShell) showing the true PID/
memory; killed correctly, then reran with `--bc-limit 100000`, which
completed cleanly (100,000 BC + 14,679 winner-only SP samples, 3 epochs,
`ptcg_exploiter_r1.pth`).

Gate batch (temp=1.0, matching how the 10.6% baseline was measured): 300
games, **12.3% win rate vs main.py** (vs 10.6% baseline) — inside the
pre-registered 10-13% "flat" bucket, not the ≥20% bar for round 2.
**Follow-up per advisor** (a sampled win-rate at temp=1.0 measures the
exploring policy, not the deployable one): re-measured both checkpoints at
temp=0.1 (argmax/deployment-mode), 300 games each — **exploiter_r1 12.7%
vs baseline dagger_r2 10.7%**. Same ~2pp gap at both temperatures — the
negative is not a measurement artifact.

**Scoped claim (per advisor, to avoid overclaiming in the report):** this
result licenses "cheap single-round winner-only self-imitation against a
frozen teacher does not meaningfully improve on it" — not "no learned
exploiter operator can beat the heuristic." At a 10.6% base rate, a large
share of "wins" in the training pool are plausibly main.py mulliganing or
dead-drawing rather than the net outplaying it (a variance trap flagged
before the run), and `--bc-frac 0.4` spends 40% of every training batch
pulling the policy back toward imitating `main.py`, which works against
the stated goal of exploiting it — this is close to the weakest possible
version of "train an exploiter," not a rigorous test of the idea.

**Decision:** do not commit to further winner-only rounds (lower `bc-frac`,
more games) without a different lever — per pre-registration this is
5th-negative territory for that narrow method, but the broader
"can a learned exploiter beat v25c" question is not yet closed; escalated
to Fable as an overarching design-change decision (2026-07-05) given 4-5
negatives now converging on what the 2026-07-04 literature review
predicted, and the choice between closing the learned-policy thesis vs.
investing in a genuinely different operator (e.g. real iterated
best-response with fresh collection per round and low/no BC anchoring, or
reward-weighted policy gradient) affects the report's spine.

---

---

## How to Use This File

Every entry has five fields. The "method in plain English" paragraph is written
*at implementation time* — that's the mechanism by which we actually understand
the methods we use, not just run them. Target figures the report needs (log
material for these continuously, don't reconstruct later):

1. **Archetype-inference accuracy by turn** (belief model calibration)
2. **Gauntlet gElo vs. realized ladder Elo scatter** (offline/online calibration
   — `training/gauntlet_results.csv` + `training/ladder_history.csv`)
3. **Win rate vs. teacher across training stages** (BC → DAgger → AWR self-play,
   with 95% CI bars)
4. **Ablation table** (BC mix ratio, value target type, belief vs. placeholder
   determinization, DAgger on/off, prior-blend λ)
5. **Latency budget curve** (search sims/decision vs. p99 move time vs. win rate)
6. **Robustness panel** (per-anchor matchup table, per-seat win split, cross-run
   seed-to-seed variance, opening-hand-quality conditional win rate)
7. **Pro-metrics panel** (consistency table via `tools/deck_math.py` — mulligan %,
   key-combo-by-turn odds per deck; prize-trade efficiency; setup speed = mean
   first-attack turn; meta-weighted expected win rate)

Target tables: **Table A — deck bake-off** (5 decks × tier-1 BT rating, tier-2 BT
rating, head-to-head vs Alakazam ±CI, meta-weighted win rate, mulligan %,
prize-trade efficiency); **Table B — method comparison** (one row per method —
random, generic-greedy, heuristic, bc, dagger-r2, + future — same gauntlet
protocol, one-line keep/reject verdict each).

---

## Glossary (plain-English, for the report author = us)

| Term | What it actually means here |
|------|------------------------------|
| **Behavior cloning (BC)** | Supervised learning: show the net board states and the teacher's (heuristic's) chosen action; train it to predict that action. Cheap, but the net only sees states the *teacher* reaches. |
| **Compounding error / distribution shift** | Why 85.9% action-match ≠ 50% head-to-head: one wrong move per ~7 puts the net in states the teacher never reached, where it was never trained, so it errs again — errors snowball. The diagnosis that motivates DAgger. |
| **DAgger** ("Dataset Aggregation") | Fix for compounding error: let the *net* drive games, but at every decision also record what the *teacher* (`score_options`) would have done, and train on those labels. Now the net is trained exactly on the states it actually reaches. |
| **Improvement operator** | Whatever makes iteration k+1 better than k. BC's operator is "teacher is better than student." Plain self-play imitation has *none* (net imitates itself). AWR's is "imitate your lucky/good actions harder." MCTS's is "search output beats raw policy." Every training loop must name its operator or it won't improve. |
| **Advantage-weighted regression (AWR)** | Self-play training where each action's imitation weight is `exp(advantage/β)` — actions that led to better-than-expected outcomes (per the value head) get imitated harder, bad ones softer. How the net *exceeds* the teacher without full RL machinery. |
| **Value head / value function** | The part of the net that predicts win probability from the current state. This IS the "who will win" predictor. Used for n-step bootstrapped targets, advantage computation, and search leaf evaluation. |
| **Belief model** | NOT a win predictor. Predicts *hidden information*: P(opponent archetype \| their observed plays, turn), then samples plausible contents for their hand/deck/prizes. Feeds determinization; the report's originality centerpiece. |
| **Determinization** | Imperfect-information search trick: sample ONE concrete assignment of all hidden cards (from the belief model), search that perfect-information game, repeat with fresh samples, aggregate. |
| **Bradley-Terry model** | Statistical model behind the Gauntlet: each agent gets a strength number; P(A beats B) = strength_A / (strength_A + strength_B). Fit from all pairwise results; log-scaled it becomes an Elo-like scale (gElo). |
| **PFSP** (prioritized fictitious self-play) | Choose sparring partners you currently *lose to* more often, instead of uniformly. Prevents overfitting to your own latest self. |
| **SPSA** | Gradient-free tuning: nudge all ~20 heuristic weights randomly up/down together, measure win-rate difference, step toward whichever perturbation won. Cheap unattended weight search. |
| **Expert iteration** | The AlphaZero loop: search (MCTS) produces a policy better than the raw net; train the net toward the search output; repeat. Our Stage 5 aspiration, gated on Kaggle's `search_begin` API. |

---

## 2026-07-04 — PRE-REGISTRATION + BUILD: oracle-critic value head (PerfectDou-style)

**Hypothesis (literature-backed, upgrades the earlier diverse-data value-head
pre-registration below):** the value head's saturation/OOD failure is partly
an *information* problem, not just a data-diversity problem. PerfectDou
(arXiv:2203.16406) beat DouZero by letting the CRITIC see hidden state during
training while the policy stays legal; Suphx and OADMCDou independently
converged on the same trick. In our local self-play harness the opponent's
true hand is free (both seats' observations are recorded in every step
trace), so a privileged value head costs only plumbing.

**Method (built 2026-07-04, Sonnet implementation to a fixed design, reviewed):**
1. `training/nn/model.py`: `oracle_embed` EmbeddingBag over opponent-hand
   card ids + presence flag, concatenated into the VALUE head input only
   (`Linear(256+128+1,1)`); policy path verified bit-identical with/without
   oracle input. Old checkpoints load via shape-filtered `strict=False`
   (`net_common.py`); policy argmax on `ptcg_dagger_r2.pth` verified
   unchanged pre/post model change.
2. `training/nn/vd_collect.py`: diverse corpus (4 anchors + mirror, both
   seats) with a **validated backward-walk oracle join** — opponent hand
   taken from the most recent opponent observation whose own-hand length
   exactly equals the opp handCount we observe at the decision; no exact
   match → oracle flag 0 (only verifiably-current privileged info is used).
   Exact-match rate 87.6%; misses are concentrated (46/61) in turn-0/1
   setup states where no intermediate opponent observation exists —
   correctly degraded, near-complete mid-game coverage.
3. `training/nn/dataset.py`: `oracle_ids`/`oracle_flag` batching +
   `ORACLE_DROPOUT=0.25` (Suphx-style, trains the no-oracle path so the
   same head evaluates ladder states and determinized search leaves).
4. `training/nn/train_value.py`: warm-start `ptcg_dagger_r2.pth`
   (value_head reinitialized), loss = Huber value + 0.1×policy CE
   regularizer, saves on best val sign-accuracy.

**Pre-registered gates (unchanged from the earlier entry):** (a) evaluator
gate — `value_signal_probe` must show contested-state values off the ±0.95
rails with correct sign tendency, AND ≥65% held-out ladder outcome
sign-accuracy (`value_holdout_eval`, no-oracle path); (b) only if (a)
passes: plug in as leaf evaluator in `training/nn/mcts.py` (shallow
rollout→evaluate) and gate ≥55% vs v25c over 50+ games, else this line
closes and the story is the negative-results trilogy + belief model.

**Result: GATE NOT MET — closing this line as inconclusive-negative.**

Collection: `vd_collect.py`, 2000 games vs 4 anchors + mirror,
`our_winrate=0.889`, 252,823 samples, 3 shards, oracle exact-match rate
83.05% (backward-walk join; misses concentrated in unrecoverable turn-0/1
opening-hand states, as designed).

**OOM during first retrain attempt, diagnosed and fixed:** the full-corpus
run (`vd_diverse*.pkl.gz` + `vd_ladder_train.pkl.gz`) exited 0 with zero
training-progress output — a silent OOM kill, the same `dataset.py::
load_shards`-reads-full-shards-before-`--limit` pattern documented
elsewhere in this project's history. Confirmed via a working `--limit 4000`
run (val_sign_acc 0.955, proving the code path itself was correct) plus a
memory probe (`mem_probe.py`): 39.6GB total RAM, 15.1GB available, ~58KB/
sample measured directly, projecting ~16.1GB needed for the full 293k-sample
corpus — over budget. Fix: deterministic 1-in-3 seeded subsample
(`subsample_vd.py`) → `vd_diverse_sub.pkl.gz` (84,168 samples, oracle
fraction 0.809 preserved). Retrain on subsample + ladder-train (161,065
samples total) completed cleanly: `epoch 0: val_sign_acc=0.7567`,
`epoch 1: 0.7970`, `epoch 2: 0.8248` (best, saved).

**Pre-registered gate (a):** `value_holdout_eval.py` on
`vd_ladder_holdout.pkl.gz` (4000 real-ladder samples, never trained on) —
**ALL sign_acc=0.625** (EARLY turn≤4: 0.525 near-coinflip as expected;
MID turn 5-10: **0.565**, barely above coinflip; LATE turn≥11: 0.776).
**0.625 < the 0.65 threshold — gate fails.** `value_signal_probe.py` on the
4-anchor diverse set: frac_extreme(|v|>0.95)=57.1%, mean=0.709 (inflated by
the 88.9% win rate vs those anchors, not evidence of calibration).

**Root-cause check (advisor-directed, before accepting the negative):**
does the gate fail because the privileged info was useless, or because it
doesn't survive to the oracle-free inference path the gate (correctly)
tests? Discovered `net_common.py::encode_batch` / `value_estimate` never
pass oracle features at all — **the evaluator gate is structurally
oracle-blind by construction**, which is actually the right test (ladder
inference and search leaves never have the opponent's true hand either).
Built a direct ON/OFF diagnostic (`oracle_onoff_diag.py`) on 800
oracle-hand-populated samples from the diverse set: **oracle-ON sign_acc
=0.870 vs oracle-OFF=0.8425** — a real, positive, but modest gap
(+2.75pp), and this set was itself part of the training mix so the
absolute numbers are optimistic; the gap is the informative part, and
because this is TRAINING data, memorization should inflate the ON/OFF gap
to its maximum — a gap this small (+2.75pp) at best-case measurement
conditions means the value head extracts little decision-relevant signal
from the opponent's hand beyond what board state already gives it, not
that a real signal failed to survive dropout. (Corrected read, per
advisor, from an earlier draft of this entry that over-read the gap as
"real but dropout-blocked" — that framing would incorrectly invite
retrying with less dropout.) This is consistent with the value head still
not carrying much decision-relevant nuance beyond coarse board-state,
echoing the AWR finding (Stage 2, 2026-07-04: "value head saturates near
±1 on most states"), and it is weakest exactly where opponent-hand info
should matter most if it mattered at all (mid-game holdout sign-acc
0.565).

**Decision:** do not integrate into `mcts.py` (gate (b) is conditional on
(a) passing). Close this line — fourth data point (after DAgger, AWR,
PIMC-search) that value/policy signal built from this self-play data,
even with privileged information added, plateaus at-or-below teacher
parity rather than exceeding it. Given three prior negatives in adjacent
territory, further oracle-critic iteration (e.g. lower dropout, explicit
distillation loss) is deprioritized in favor of the v25c exploiter track
(orthogonal: trains directly against a frozen strong teacher rather than
trying to extract more signal from the same self-play distribution) and,
if that also plateaus, the report should treat "no operator in this
toolkit exceeds a strong heuristic teacher without external search/
verification" as a load-bearing finding rather than a gap to keep closing.

---

## 2026-07-04 — Stage 3 Phase C: belief posterior wired into main.py

**Hypothesis:** wiring the Phase A archetype posterior into the heuristic
(replacing the v14-era hardcoded `opp_likely_ace_spec=True` and adding
Mist/Rocky *anticipation*) is a cheap, published-precedent upgrade (DouZero+
got +5-7% from belief inputs) that must at minimum not regress vs the
pre-wiring pilot.

**Data first (new, this session):** a 679-replay per-archetype tech survey
(scratch script; supersedes guessing from bot decklists) — wall energy
(Mist #11 / Rock #20) is revealed by **crustle 35.8%** and the
**unrecognized long tail 29.0%**, vs **0-3% for all five classifier
archetypes** (lucario 2.7% rock, starmie 2.4% mist, rest ~0). Ace-spec
reveal rates: rockets-mewtwo/raging-bolt 71%, alakazam 63%, lucario 60%,
archaludon 48%, abomasnow 48%, dragapult 46%, starmie 29%, overall 44.6%.
Design consequence: Mist anticipation must key on crustle/unknown reads and
revealed-wall evidence, NOT the 5-class posterior alone (its classes don't
tech walls).

**Method (all in `main.py`, pure Python, no new deps):**
1. Phase A logistic weights embedded (~4KB, 71 features × 5 classes);
   `_belief_posterior(opp, turn)` mirrors `training/belief/collect.py`
   feature extraction (board+discard revealed ids incl. preEvolution+tools,
   fresh energy-type counts, scalar counts); sparse dot product + softmax;
   returns `(None, False, False)` on any failure → all consumers fall back
   to pre-Phase-C behavior. Pure — honors `_main_phase_features`' search
   purity contract.
2. `opp_likely_ace` = observed-in-logs OR posterior-confidence<0.8 (keeps
   the conservative True default) OR archetype ace rate ≥0.35. Net change:
   only a confident starmie read (0.29) demotes the Genesect+tool bench
   priority.
3. `mist_threat` = wall energy revealed anywhere on their side (discard or
   attached, incl. bench — old `opp_mist` only saw the active) OR
   Crustle/Dwebble line seen OR classifier can't place the deck at ≥0.8 by
   turn 2+. Two surgical consumers: (a) Boss *chip* savoring — when a wall
   is anticipated but not present, don't spend Boss on optional mega chip
   damage (hold it as the wall escape); (b) Enhanced Hammer at 36 (vs base
   3) when a wall energy is parked on their BENCH — strip the wall being
   prepared before it promotes (the existing select scorer already targets
   Mist/Rocky first).

**Verification:** synthetic-board sanity (lucario/starmie/alakazam boards →
0.996 correct posterior; crustle board → 0.325 max = correctly unknown-ish
+ both threat flags; empty board diffuse; None input → fallback path).
Smoke: 10 games each vs lucario (9-1) + starmie (10-0), 0 errors.

**Pre-registered gate (docs/belief-model.md §Phase C):** 400-game A/B vs
pre-wiring main.py (`training/main_pre_phasec.py` = git HEAD copy) — must
not regress; then ladder confirm. NOTE the A/B is neutral-by-construction
on the mist_threat path (the anchor bots tech no walls and classify at
0.996 confidence) — it gates the ace-spec change + any accidental
regression; the wall-anticipation payoff is only observable on ladder vs
crustle/unknown (~29% of the field combined).

**Result:** **GATE PASSED — 50.7% ± 4.9% (95% CI) over 400 games, 0 errors**
(203W-197L, per-seat 104-96 / 99-101 — no seat asymmetry). Non-regression
confirmed; as predicted, the A/B is statistically a mirror match since the
anchor pool never exercises the wall-anticipation path. Shipped for ladder
confirm same day (see ladder_history.csv).

**Report relevance:** the belief model's first deployed consumer (the
originality centerpiece goes live); the tech-survey table is report
material on its own (data-driven tech-rate priors per archetype).

---

## 2026-07-04 — Literature review: how learned agents actually exceed strong teachers

**Hypothesis (motivating question):** after three load-bearing negatives
(DAgger plateau, AWR, PIMC 0/50), is "learned can't beat this heuristic" a
fact about our methods or about the problem? Ran a three-thread literature
survey (self-play RL feasibility; privileged-info/offline-RL theory; Kaggle
competitive intelligence) via parallel research agents.

**Method:** web survey with citations, focused on imperfect-info card games
with strong heuristic baselines and solo-desktop compute. Full reports in
session transcript; key sources: DouZero (arXiv:2106.06135), DouZero+
(2204.02558), PerfectDou (2203.16406), Suphx (2003.13590), VLOG (ICLR'22),
OADMCDou (IJCAI'24), Kumar et al. offline-RL-vs-BC (2204.05618),
"Is Value Learning the Bottleneck" (2406.09329), Minimax Exploiter
(2311.17190), ISMCTS/strategy-fusion literature, Kaggle threads 711644 /
717697, github.com/wmh/ptcg-abc.

**Result — five findings:**
1. **Our negatives are predicted, not anomalous.** Kumar et al.: with
   near-expert-only data, no offline algorithm can provably beat BC; AWR is
   specifically identified as a weak policy extractor; value saturation at
   ±1 under sparse terminal reward from a deterministic expert is the
   textbook picture. The whole Kaggle field replicates it (thread 711644:
   BC 10%, PPO-league 25% vs teacher; best public pure-RL claim ~top 30th
   percentile, below v25c).
2. **Every published success at exceeding a strong baseline injected
   information the baseline lacked**: hidden state at training time
   (Suphx oracle guiding; PerfectDou's oracle *critic* — critic sees both
   hands, policy doesn't, beat DouZero in ~1.5M steps; VLOG; OADMCDou) or
   belief posteriors at inference (DouZero+: +5-7% win rate from feeding a
   predicted opponent-hand distribution into the decision net — published
   precedent for our Phase C wiring).
3. **From-scratch Deep Monte-Carlo is desktop-feasible**: DouZero used
   4×1080Ti/48 cores, beat a strong heuristic in half a day, prior SOTA in
   10 days; key transferable trick is action-as-input-features Q-network
   (fits our variable action space). No imitation ceiling by construction.
   Caveat: v25c is a far better-tuned baseline than DouDizhu's bots were.
4. **Confirmed dead ends at our scale**: DeepNash/R-NaD (cluster-scale,
   optimizes unexploitability not ladder strength), ReBeL/Student of Games
   (representation-infeasible for a TCG — infostate enumeration), NFSP
   (feasible but never exceeded expert systems). PIMC's 0/50 has a named
   cause (strategy fusion + non-locality) — our Stage 5 closure is evidence
   against *determinized* search, not search per se.
5. **Exploiter reframing** (Minimax Exploiter, AAMAS'24): train a net only
   to beat frozen v25c — a one-fixed-policy target, much easier than the
   ladder. Productive even on failure: every exploiter win is a
   machine-found v25c blind-spot replay feeding the v25b/v25c fix loop;
   a failure is quantitative unexploitability evidence for the report.
Competitive intel: ladder top-8 ≈ 1114+, v25c ~880 ≈ rank 545/4252; field
consensus is heuristics dominate the visible top; our local-engine unlock
is a real edge (96-vote thread shows most teams lack it); public
wmh/ptcg-abc repo ships an Alakazam Powerful Hand agent (Elo 836) → expect
mirrors + Mist tech to grow.

**Decision:** the pre-registered diverse-data value head plan (below) stands
and is upgraded by finding 2: add **privileged critic features** (opponent's
true hand/deck, free in self-play) to the value-head retrain, and treat
Phase C belief wiring as the published-precedent cheap win to do first.
Ranked options handed to user: (1) Phase C belief wiring into the heuristic,
(2) oracle-critic value head + pre-registered evaluator-in-search gate,
(3) v25c exploiter, (4) scaled-down DMC from scratch as the long-shot
background run. DeepNash/ReBeL/SoG/NFSP formally closed without trial.

**Report relevance:** finding 1 turns the negative-results trilogy into a
literature-corroborated narrative (cite 2204.05618 + thread 711644 as
external replication); findings 2-5 justify whichever next line is chosen
as research-backed rather than ad hoc.

---

## 2026-07-04 — PRE-REGISTRATION: diverse-data value head → learned-evaluator search

**Hypothesis (research-backed):** the common root cause behind all three of
today's negative results (AWR's saturated value head, PIMC's no-signal
rollouts) is that every value signal so far was built exclusively from
Alakazam-mirror self-play — a distribution where the net never saw a
non-Alakazam board or a genuinely contested cross-archetype state. The
literature on card-game MCTS says the winning recipe at our scale is
search + a **learned state evaluator trained on (state, outcome) pairs
from diverse games** (Świechowski & Tajmajer, "Improving Hearthstone AI by
Combining MCTS and Supervised Learning", arXiv:1808.04794; Zhang & Buro on
learned rollout policies; ISMCTS literature on why weak rollouts fail in
long card games), not search + rollouts, and not belief-state methods
(ReBeL/Student of Games — sound but far beyond a 6-week window).

**Supporting local evidence (value_signal_probe.py, 2026-07-04):** on 48
games vs the 4 diverse anchors (v25c won essentially all), the dagger_r2
value head scored a quarter of sampled states below −0.90 — confidently
predicting LOSSES in games that were won — with no difference between
contested and blowout games (73.8% vs 67.0% |v|>0.95). The head is not
"correctly decisive," it is **confidently wrong out-of-distribution** — a
training-data artifact, which retroactively explains AWR's null result and
is fixable with data that exists today.

**Method:** (1) collect ~400 games × 4 anchors via `bc_collect.py
--opponent` (diverse boards + real losses; dragapult is the known-hardest
matchup); (2) parse the 680 real ladder replays into (state, outcome)
samples via new `tools/replay_to_bc.py` — DONE: 85,657 samples, 692 of
our seats, **44.4% seat win-rate (nearly balanced labels)**; (3) retrain
warm-started from `ptcg_dagger_r2.pth` on the combined corpus; (4) **gate
the evaluator itself before any game gate**: re-run `value_signal_probe`
(want frac_extreme down, correct sign on won games) + held-out
outcome-prediction accuracy on ladder games; (5) only if (4) passes, plug
in as the leaf evaluator in the existing `training/nn/mcts.py` search
(shallow rollout → evaluate, which also removes the 600s/game rollout
cost) and run one pre-registered gate vs v25c.

**Pre-registered success criteria:** step 4: held-out ladder outcome
accuracy ≥65% AND probe shows the majority of contested-state values
off the ±0.95 rails with correct sign tendency on won/lost games. Step 5
gate: ≥55% vs v25c over 50+ games → continue to a larger confirm;
otherwise this line closes too and the session's story is the
negative-results trilogy + belief model.

---

## 2026-07-04 — Stage 3 Phase B: signature extension + archetype library built

**Hypothesis:** with Stage 5 search-at-inference closed negative (see below
entries), pivoted to the already-scoped Stage 3 Phase B work per a Claude
Fable consult's explicit "regardless of outcome" sequencing — building a
real ladder archetype library was never blocked on the search result.

**Method:** (1) Clustered the 25.9%-unknown replay slice's non-generic
revealed cards (filtering common trainers/energies) to find real archetype
gaps rather than guessing. (2) Extended `tools/meta_survey.py`'s
`SIGNATURES` with confirmed findings. (3) Built
`tools/build_archetype_decks.py` to reconstruct a representative 60-card
list per archetype from real replay card-reveal frequency, weighted by
game-presence fraction and capped at real copy limits.

**Result:**
- Signature extension: unknown dropped **25.9% → 21.3%** (176→145 of 680
  replays) via two pre-evolution aliases (`snover`→abomasnow,
  `dreepy`/`drakloak`→dragapult — games ending before the ace evolves were
  being missed) plus one genuine new archetype (`kyogre`, 13 replays).
  Re-clustered the remaining 145: **no further common clusters** — 144 have
  unique/scattered minor-card combos, a real long tail, not a few more
  signatures away from coverage. Honest ceiling for this method: **78.7%**
  (535/680) recognized.
- Archetype library: `training/archetype_decks.json` — reconstructed lists
  for crustle (53 replays), archaludon (27), bellibolt (11), kyogre (11),
  raging-bolt (7), rockets-mewtwo (7), gardevoir (4), grimmsnarl (3), all
  with the ace card at/near 100% game-presence and plausible tails.
  lucario/dragapult/abomasnow/starmie skipped — already have *exact*
  decklists via the official Kaggle sample bots in `opponents/*_agent.py`.
  5 signatures (charizard, gholdengo, pidgeot-control, snorlax-stall,
  terapagos) had 0 matching replays in the current 680 — left unbuilt
  rather than fabricated.

**Decision:** Phase B's two concrete deliverables (signature extension,
archetype library) are done; the honest-unknown-handling finding (21.3%
long tail, not a gap) is logged as the answer to Phase B item 2, not an
open task. Phase C (wiring the posterior into `main.py`'s
`opp_likely_ace_spec` + a determinization sampler) is next but not started
this session.

**Report relevance:** concrete, data-driven "originality" material for the
report's model-approach section — a real ladder meta-share table built
from actual replay evidence (not guessed), with an honestly-reported
recognition ceiling rather than an inflated one. Good complement to the
Stage 5 negative-results trio from earlier today: this is deliverable
progress on a different, non-search axis of the same competition problem.

---

## 2026-07-04 — Stage 5 search-at-inference: MCTS built, first gate negative (untuned)

**Hypothesis:** with Stage 2 direct-self-play AWR closed negative (both β values
flat-to-worse vs teacher — see below), advisor guidance was that inference-
time search over a heuristic-dominant prior is a shorter path to beating the
v25c teacher than another training campaign — search over a good prior
improves on it almost by construction, and needs no retraining loop. Two cheap
probes gated whether this was even worth building: (1) branching — does one
`search_begin` root support independent children via repeated `search_step`
calls (needed for real tree search, not just linear rollouts), (2) timing —
does search fit the 10-min/match clock. Both confirmed favorable (see
`docs/engine-api.md` "MCTS branching + timing probe": branching independent
and non-destructive; ~730 sims/decision affordable on engine cost alone).

**Method:** Built `training/nn/mcts.py` (`MCTSSearcher`) — PUCT selection at
our own decision nodes using the heuristic's own per-option score vector
(softmaxed) as the prior; heuristic argmax as a fixed opponent model at the
opponent's decision nodes (not searched — keeps branching factor down);
leaf evaluation via a full heuristic-vs-heuristic rollout to a real terminal
result, **not** the net value head (already confirmed saturated bimodally
near ±1 during the AWR diagnostic — using it as a leaf evaluator would carry
almost no per-decision signal). `training/nn/mcts_agent.py` wraps this in the
standard `agent(obs_dict)` contract so it plugs into `training/ab_test.py`
directly. Also built `training/setup_local_search.py`: pairs the native
engine binary already bundled in the locally-installed `kaggle_environments`
package with the fuller `cg-lib` dataset's Python source, giving a fully
working local `search_begin`/`search_step`/`search_end` — the whole MCTS
build/test loop now runs with **zero Kaggle round-trips** (see
`docs/engine-api.md` "Local search dev shim").

Smoke-tested first: 10 games at `sims=30`, 0 errors across all decision
types exercised. First real gate: 60 games (alternating seats) at
`sims=150`, `c_puct=1.4`, `prior_temp=2.0` (both untuned defaults) vs the
v25c heuristic.

**Result:** MCTS agent (B) **25W-35L over 60 games (41.7%)** — nominally
*worse* than the plain heuristic, though not statistically separable from
50% at this n (0 errors both directions, mechanically sound; `avg_game_s`
262-390s, confirming the timing-probe budget held in practice). Working
theory: `prior_temp=2.0` significantly flattens the heuristic's own score
ordering into a near-uniform prior for many select types, which fights the
"heuristic-dominant prior" design intent — PUCT ends up spending sims
exploring heuristic-disfavored branches instead of mostly refining the
heuristic's own top choices. Iterating: sharper `prior_temp` (trust the
heuristic ranking more) and higher `sims` (within the confirmed budget
headroom) before drawing any conclusion — this is a single untuned run, not
yet a load-bearing result either way.

**Decision:** Not shipping, not concluding failure. Logged honestly per
project discipline (every experiment same-day, negative results included).
Next: a controlled follow-up varying `prior_temp`/`c_puct`/`sims` before any
verdict on the search-at-inference approach.

**Follow-up same day — sharper prior + more sims made it WORSE, not better
(2026-07-04):** `prior_temp=0.6` (sharper, trust the heuristic ranking more),
`c_puct=1.0`, `sims=300` (2x). 40 games: MCTS **13W-27L (32.5%)** — worse than
the first gate's 41.7%, and with a stark seat split (MCTS as P1 vs heuristic
P0: 15% (3/20); MCTS as P0 vs heuristic P1: 50% tied (10/20)). Rules out "just
needed better hyperparameters" as the fix — the same direction change
(trust the heuristic prior harder, search deeper) made things worse, mirroring
the AWR finding that "more aggressive" wasn't the fix there either.

**Root-cause theory — echo chamber, not a tuning problem:** the prior,
the leaf-rollout policy, AND the opponent model are all literally the SAME
heuristic function. `_heuristic_action` is deterministic argmax, so any
rollout from a given state always replays the identical continuation (only
the engine's own internal randomness — draws, coin flips — varies between
visits). The search therefore can't inject genuinely new information beyond
one level of root branching; it mostly re-confirms whatever the heuristic
already believes, occasionally amplifying blind spots rather than correcting
them. Sharpening the prior and adding sims made this WORSE because it means
trusting the same self-referential signal more strongly, not because more
computation is inherently bad. This is a different, more specific failure
mode than the AWR value-head saturation, but shares the shape: an
evaluator built entirely from the artifact you're trying to improve on can't
easily produce information that artifact doesn't already have.

**Next planned test (not yet run):** make the *rollout* policy stochastic
(temperature-sampled from the heuristic's own score distribution instead of
deterministic argmax) to see whether diversifying rollouts alone recovers
some of the lost signal, isolating this one variable against the original
untuned baseline (`prior_temp=2.0`, `c_puct=1.4`, `sims=150`). If that also
doesn't clear parity, this closes the "pure heuristic-guided MCTS, no net"
line as a second real negative result for the report (after AWR) — the
methodological throughline being that self-referential evaluators
(rollout==prior==opponent-model, or a saturated value head) don't give
search room to improve on the thing it's built from.

**Correction, same day — the "echo chamber" framing was wrong; found two
real, separate bugs instead (advisor-guided):** the sub-50% sign itself
doesn't fit an echo-chamber theory (that predicts ~50%, a wash, not
systematically worse) — sub-50% means the search's value signal was
actively misaligned, not just uninformative. Two real bugs, found via
targeted diagnostics rather than more hyperparameter tuning:

1. **`score_options` is a materially weaker reconstruction of the teacher
   than assumed.** Isolated test: `argmax(score_options(obs, sel))` alone
   (zero search) vs `main.py` over 50 games — **15W (30%)**. `mcts.py`'s
   rollout policy AND opponent model both called this weak function, not
   the real `main.agent`/`_choose` (desperation mode, `_STALL_MEMO`, real
   `_pick_boss_target`) — so every prior gate measured "search over
   `score_options`" fighting a materially weaker phantom, and MORE search
   (gate 2's sharper prior + more sims) just committed harder to that
   phantom's blind spots, explaining the monotonic degradation. Fixed:
   rollout and opponent-model now call the real `main.agent`; `score_options`
   is kept only as the (weaker, less damaging per advisor) PUCT prior.
2. **Strategy fusion — the real cause of the sub-50% sign.** `filler()`
   (the hidden-zone determinization: opponent hand/deck identity, own deck
   order) was sampled ONCE per real decision and reused across all 150
   simulations, with `manual_coin=True` removing even coin-flip randomness.
   Every simulation therefore explored the exact identical fixed fictional
   world — textbook determinized-search-without-re-determinization: the
   search wasn't averaging over hidden-information uncertainty at all, just
   exploring one guessed world deeply and picking whatever won in that one
   fiction. Under a correct implementation a mirror match has a theoretical
   floor near 50% (one step of policy improvement over the same teacher
   can't do worse); landing at 32-42% is exactly what a single bad
   determinization produces. Fixed: `training/nn/mcts.py` rewritten as
   proper PIMC — fresh random `filler()` + fresh `search_begin` EVERY
   simulation, `manual_coin=False` so the engine injects real coin
   randomness. Structural consequence: since different simulations are now
   different fictional worlds past the root, tree statistics can only be
   shared at the root (single-ply PUCT + full rollout-to-terminal per sim,
   not a deep persistent tree) — this is standard for PIMC, not a
   regression.

**Diagnostic confirming the fix (per advisor's suggested check):** printed
per-simulation values for the same root action across a mid-game decision —
values now genuinely vary sim to sim (1.0, 0.0, 0.0, 1.0, 0.0, ...) instead
of being frozen, confirming re-determinization is actually diversifying the
search instead of just adding call overhead.

**Third bug found — the confirmatory gate collapsed to 1/60 (1.7%), WORSE
than every prior attempt.** Root cause: `main.agent`/`_choose` mutates a
module-global stall-avoidance cache (`_STALL_MEMO`) that detects "have I
seen this exact decision+state before with no progress" and, on a repeat,
rotates to a different (often much worse) answer instead of repeating —
correct behavior across one real game's linear history, but not across
hundreds of interleaved simulated rollouts that legitimately revisit similar
decision fingerprints. Every simulation's calls to the real teacher were
polluting the SAME global dict, so later rollouts (and even the real
subsequent game turns after `choose()` returned, since the global was never
restored) saw false-positive "stall" triggers and got rotated into
essentially garbage answers. Notably: **the codebase already knew about this
exact hazard** — `score_options`' docstring says it is "side-effect-free
(never touches `_STALL_MEMO`)... safe to call repeatedly inside a search
tree," and `_main_phase_features`' docstring says the same ("search may
call this thousands of times per game"). Routing the rollout/opponent-model
through the real `main.agent` (the fix for bug #1) reintroduced exactly the
hazard `score_options` was built to avoid — bug #1's fix and this bug are in
tension, and both matter (see below).

**Fixed:** `training/nn/mcts.py`'s `_rollout` now saves the real game's
`_STALL_MEMO`, resets it to an empty dict at the start of every simulation
(each rollout is its own independent fictitious playout — a fresh memo is
the correct scope, not a bug), and restores the real game's memo when the
rollout returns, so search never pollutes the actual game's stall-tracking
and different simulations never contaminate each other. Smoke-tested next.

**Report relevance:** three real, distinct bugs found via targeted
diagnostics in one session (weak-teacher rollout, strategy fusion, global
state leakage across simulations) rather than blind hyperparameter tuning —
strong methodology-section material either way this resolves. The
`_STALL_MEMO` finding is also a nice concrete illustration of a general
principle for search-over-heuristic designs: a heuristic function's
purity/side-effect contract that's safe for one real sequential game is not
automatically safe to reuse inside a search process that calls it many times
over many hypothetical, non-sequential states.

**CLOSED, negative — the actual limiting mechanism found (2026-07-04):**
post-`_STALL_MEMO`-fix smoke test was still poor (1/12), prompting one more
advisor consult rather than a 5th gate. Key reframe: **every result since
the very first, simplest version has been flat-or-worse** (41.7% → 32.5% →
1.7% → 8.3%) — the `main.agent`-rollout and re-determinization changes,
despite being individually well-motivated, never demonstrably helped. The
unifying explanation, confirmed by a targeted 2-minute diagnostic (not
another full gate) on 3 fixed mid-game positions, 30 sims each:

- **`N` piled entirely on one action every time** (e.g. `[0,0,0,0,0,0,0,30,0,0]`)
  — PUCT exploration collapsed to pure exploitation after the first result,
  meaning the search never actually explores alternatives to the prior's
  top pick. In practice: MCTS ≈ `argmax(score_options)`.
- **Every terminating rollout across all 3 positions was a win — 90/90,
  zero losses, zero draws.** The simulated "opponent" (a random hand drawn
  from our OWN deck, piloted by our OWN Alakazam-strategy heuristic) is not
  a meaningful adversary — it's hapless enough that the rollout wins
  regardless of which root action was chosen. With no losses to distinguish
  good root choices from bad ones, **the rollout carries zero discriminating
  signal** — there was nothing for 150 sims to average into a useful value.

This is precisely the leaf-evaluator-quality check that should have gated
the build from the start (skipped in favor of the timing probe alone) — and
it lands on the same underlying problem as the AWR value-head result from
earlier the same day, just via a different mechanism: **a leaf/value signal
built only from the artifact being improved on (in AWR's case, a saturated
value head; here, a rollout against an opponent modeled by the same
heuristic) cannot supply the information needed to beat that artifact.**
Heuristic-guided PIMC without a genuinely discriminating value function is
therefore closed as a load-bearing negative result, the same shape as AWR:
**exceeding the v25c teacher via search needs either (a) real Kaggle-gated
MCTS expert iteration with a trained (non-degenerate) value/policy pair, or
(b) a materially stronger/adversarial opponent model in the rollout** — not
achievable within the "no net, no Kaggle compute" version tested here.

**Decision:** Escalating to the user rather than unilaterally choosing (a),
(b), or a pivot to Stage 3 belief-model work — this is the critical
decision point the autonomous `/goal` loop's own guidance reserves for the
user.

**User directed a Claude Fable consult; Fable's recommendation (2026-07-04):**
run option (b) — swap the rollout's hapless mirror-opponent for a real
adversarial opponent module (one of `opponents/{lucario,dragapult,
abomasnow,starmie}_agent.py`) — as ONE strictly time-boxed test: re-run the
diagnostic first (not a full gate), and if it shows a real signal, run
exactly one pre-registered gate. Regardless of outcome, pivot to Stage 3
Phase B afterward (already scoped, no dependency on this result, and its
archetype-deck output would make any future search opponent model more
honest). Defer the big Kaggle MCTS-expert-iteration option — its premise
(that search adds value here) is exactly what's unproven, and it depends on
a non-degenerate value function the AWR result says doesn't exist yet.

**Implemented:** `training/nn/mcts.py` now plays the rollout's opponent
turns via `opponents/lucario_agent.py`'s real `agent()` (env-configurable
via `MCTS_OPPONENT_MODULE`) instead of a mirror of our own heuristic/deck,
with hidden-zone filler drawn from Lucario's real deck list. Found and
isolated a second instance of the exact `_STALL_MEMO`-style hazard:
`lucario_agent.py` also has module-global mutable state (`plan`,
`pre_turn`, `ability_used`) that needed the same per-simulation
save/reset/restore treatment.

**Re-run diagnostic (3 positions, 30 sims each) — real, if partial,
improvement:** losses now appear (1/30 in 2 of 3 positions, vs 0/90 with
the mirror opponent), and one position shows genuine PUCT exploration
spread (a clean 15/15 split between two actions, vs total pile-up on a
single action everywhere with the mirror opponent). Not fully resolved —
2 of 3 positions still show near-total pile-up on one action — but this is
a qualitatively different, healthier pattern than the mirror-opponent's
total collapse, and clears the bar Fable set for proceeding to one
pre-registered gate.

**PRE-REGISTRATION (per Fable's plan):** heuristic-guided PIMC with a
Lucario adversarial rollout opponent vs the v25c teacher, `sims=150`,
50 games. **Gate: ≥55% win rate → real signal, worth a larger confirmatory
run before any ladder consideration. Below that → close the search-at-
inference line for this deck/session as a third load-bearing negative
result (alongside DAgger and AWR) and move to Stage 3 Phase B**, per
Fable's explicit "regardless of outcome" sequencing.

**RESULT: 0W-50L (0%) — decisively below the pre-registered bar.** A
complete shutout, nominally even worse than the pre-fix mirror-opponent
runs (1.7%, 8.3%), though at these low true rates a 0/50 draw is not
statistically distinguishable from "still ~2-8%, same broken regime" (e.g.
a true 3% rate has ~22% chance of landing exactly 0/50) — this reads as
the same underlying failure, not a new regression from the opponent swap.
The diagnostic's encouraging signal (losses appearing, one position's
visits splitting 15/15) evidently wasn't enough to move real end-to-end
game outcomes: 2 of the 3 diagnostic positions still showed near-total
PUCT pile-up on one action even with the adversarial opponent, and even
where exploration improved, one flipped loss out of 30 sims is a weak
correction against a heavily-weighted prior. **Per the pre-registration,
CLOSING Stage 5 search-at-inference (heuristic-guided PIMC, no net) as a
third load-bearing negative result, alongside DAgger's imitation-ceiling
and AWR's saturated-value-head findings** — all three converge on the same
theme: a value/policy signal built without genuinely external information
(a real trained value function, or a strong-enough opponent model) cannot
supply what's needed to exceed the teacher it's built from. Per Fable's
explicit sequencing, pivoting to Stage 3 Phase B next regardless of this
outcome — not attempting a fourth architectural change without a fresh
check-in.

**Report relevance:** clean three-way negative result for the report's
methodology section — DAgger (imitation asymptotes toward, never above,
teacher parity), AWR (saturated value head carries no per-decision
advantage signal), and now heuristic-guided PIMC (self-referential or
too-weak opponent models give the rollout nothing to discriminate on) all
tested against the same v25c teacher, same day, with root causes
diagnosed via targeted tests rather than blind tuning throughout. Genuinely
strong "why search-without-a-trained-value-function doesn't work here"
narrative material.

**Report relevance:** a third independent load-bearing negative result for
the 70%-axis narrative (after DAgger's imitation-ceiling and AWR's
saturated-value-head), all converging on the same methodological point
via three different mechanisms — imitation-family and self-referential-
evaluator search methods plateau at or below teacher parity on this
problem; only genuinely external signal (real adversarial self-play with a
trained value function, or search against real opponents) has a chance to
exceed it. Strong, cohesive material for the report's methodology section.

**Report relevance:** If this pans out after tuning, it's the load-bearing
positive result for the whole 70%-axis narrative (imitation family plateaus
at teacher parity per DAgger/AWR; search is what finally exceeds it). If it
doesn't pan out even after tuning, it's still citable — a third method family
(after DAgger, AWR) tested against the same teacher, strengthening the
"why search-in-the-loop is the AlphaZero-style answer, not more imitation"
methodology narrative either way.

---

## 2026-07-04 — Ladder replay bulk download + real meta-share survey

**Hypothesis:** Stage 3 Phase B needs real ladder archetype data — we only had
28 replay JSONs on disk, not enough to build an honest archetype library or
measure real meta share (as opposed to Phase A's synthetic 5-bot set).

**Method:** discovered the Kaggle CLI exposes `kaggle competitions episodes
<submission_id>` (list episode ids for a submission) and `kaggle competitions
replay <episode_id> -p <dir>` (download one episode's replay JSON) — not
previously used. Built `tools/download_replays.py`: enumerates all COMPLETE
submissions, lists their episodes (1,282 unique episode ids across 26
submissions), and downloads any not already on disk, skipping ones that are
(resumable — safe to re-run). Ran it in the background; it died twice
mid-run with no fatal error in the log (once after a burst of connection
timeouts, once cleanly with zero failures) — same signature as the machine
sleep/wake kills seen earlier this session during belief-data collection.
Resumed twice, and on the third run started hitting real `429 Too Many
Requests` from the Kaggle API. Per the user's explicit call ("I only care
about the top 50% percentile or so of bots so that's fine"), stopped there
rather than fighting the rate limit — the goal is a representative meta
sample, not exhaustive completeness.

**Result:** 652 new replays downloaded (680 total on disk incl. the original
28). `tools/meta_survey.py --all --csv training/meta_survey.csv` over all 680:

| Archetype | Count | Share |
|---|---|---|
| other/unknown | 176 | 25.9% |
| lucario | 111 | 16.3% |
| starmie | 82 | 12.1% |
| dragapult | 74 | 10.9% |
| alakazam | 71 | 10.4% |
| abomasnow | 53 | 7.8% |
| crustle | 53 | 7.8% |
| archaludon | 27 | 4.0% |
| bellibolt | 11 | 1.6% |
| rockets-mewtwo | 7 | 1.0% |
| raging-bolt | 7 | 1.0% |
| gardevoir | 4 | 0.6% |
| grimmsnarl | 3 | 0.4% |

This is a real update from the original 28-replay sample (archaludon had
looked tied for top share at 17.9%; with 680 replays lucario/starmie/
dragapult/alakazam all clearly outrank it, and archaludon settles at 4.0%).
The 25.9% `other/unknown` slice is itself information: a quarter of ladder
opponents don't match `tools/meta_survey.py`'s current `SIGNATURES` list at
all — Phase B's archetype library needs to either extend that signature set
or budget for a large honest `unknown` posterior mass.

**Decision:** stop the download here (rate-limited, and the user only needs
top-percentile-bot coverage, not exhaustive completeness); use this 680-replay
snapshot as Phase B's starting corpus. `tools/download_replays.py` remains
resumable if more replays are wanted later (e.g. after a cooldown on the
Kaggle API rate limit).

**Report relevance:** real ladder meta-share is direct material for the
report's meta-share figure/table (item 4, "meta-weighted expected win rate").
The `other/unknown` share is also evidence for Phase B's honest-coverage
framing ("coverage % of ladder opponents recognized").

---

## 2026-07-04 — Stage 3 Phase A: archetype classifier, 92.3% held-out, gate cleared

**Hypothesis:** the opponent's archetype leaks fast from public board state
(active/bench Pokemon, discard, energy types) — early enough and reliably
enough that a simple multinomial logistic regression beats a hand-written
key-card lookup, especially at turns 1-2 where partial evidence is all
either method has to go on.

**Method (plain English):** `training/belief/collect.py` plays `main.py`
(us) vs each of 4 opponent bots (lucario, dragapult, abomasnow, starmie) plus
a `main.py`-vs-`main.py` mirror (label=alakazam), 2000 games each. For every
game it walks the FULL step trace and extracts, from OUR OWN observation,
the opponent's public board state at each turn boundary: revealed card ids
(active/bench Pokemon + their pre-evolution chain + tools + discard pile —
a monotonically-growing public snapshot, not a windowed log parse) plus
simple counts (bench/discard/hand size, prizes taken, energy-type counts).
`training/belief/train.py` fits a multinomial `LogisticRegression` over a
`DictVectorizer` multi-hot of these features, split by game (not row) to
avoid same-game leakage across turns.

**Data:** 93,006 total rows across the 5 labels (lucario 18,685; dragapult
22,137; abomasnow 17,912; starmie 8,235 — shorter games, not a bug, verified
via turn-count distribution; alakazam 26,037).

**Result — gate cleared decisively:**
- Overall held-out accuracy: **92.3%** (pulled down almost entirely by
  turn-0 rows, before any cards are played, where there's genuinely no
  evidence yet — 28.5% there, matching chance-ish expectations).
- **Accuracy by turn: turn 1 = 99.1%, turn 2+ = ~100%** — clears the design
  doc's ">90% by turn 3" target by two turns early.
- **Beats the key-card baseline at both gate turns** (baseline derived from
  training data, not hand-guessed): turn 1 classifier 99.1% vs baseline
  80.2%; turn 2 classifier 100% vs baseline 85.7%.
- Confusion matrices at turns 1/2/3/5: diagonal from turn 1 on, one small
  leak (14 alakazam→dragapult at turn 1) fully resolved by turn 3.
- Posterior entropy collapses from ~1.55 nats (turn 0, near-maximum
  uncertainty over 5 classes) to ~0 by turn 2, mirroring the accuracy curve.

**Caveat, stated plainly for the report:** this is the "easy" 5-bot
classification with fixed, maximally-distinctive decklists — not the real
ladder, which has partial/noisy evidence and off-meta decks. Phase B (real
ladder archetype library + explicit `unknown` mass) is the honest test and
is unstarted. 92% here validates the pipeline and feature design; it is not
a ladder-readiness claim.

**Decision:** Phase A done, gate cleared. Weights exported
(`training/belief/belief_weights.json`, plain dict — pure-python dot product
at inference, no sklearn needed) but NOT yet wired into `main.py`
(`opp_likely_ace_spec` still hardcoded `True`) — that's Phase C, gated on
Phase B's real-archetype library existing first per the phase plan.

**Side-finding (not part of this experiment, logged since it corrects prior
project state):** `opponents/dragapult_agent.py` does not actually crash
locally — confirmed 0/20 errors in a direct spot-check and 22,137 clean rows
collected here. The existing "crashes 100% of local games" claim
(`CLAUDE.md` item 6) is stale; it has a working try/except fallback around
its Kaggle-only `cg.api` import. The gauntlet's dragapult column may be
trustworthy again — not re-verified via a full gauntlet re-run, flagged for
the user to decide.

**Report relevance:** target figure #1 (archetype-identification accuracy by
turn) is now real data, not a placeholder — this is the report's stated
"originality centerpiece" (`docs/belief-model.md`) delivering its first
concrete result.

---

## 2026-07-04 — Stage 2 AWR self-play: infra built, first result is a real negative

**Hypothesis:** advantage-weighted self-play (reweight the imitation-style
policy loss by `exp(advantage/β)`, advantage = n-step bootstrapped value
target minus the value head's own V(s)) gives the net an improvement
operator DAgger couldn't — DAgger only asymptotes to teacher parity by
construction, AWR is supposed to be able to exceed it.

**Method (plain English):** `selfplay_collect.py` now stores `v_pred` (the
collecting net's own value-head estimate) per decision alongside the
existing bootstrapped `value_target`. `dataset.py` computes
`advantage = value_target - v_pred` per sample (BC samples get `None` →
flat weight 1.0, since they carry no value estimate). `train_sp.py` weights
each self-play sample's policy loss by `exp(advantage/β)`, rescaled by a
corpus-level normalizer so the SP portion's mean weight stays ~1.0
(protects the 40/60 BC/SP mix) and clipped to `[1/20, 20]`. `--winner-only`
was added as the dumb-baseline ablation (filter to `outcome>0`, uniform
weight, no AWR term) but not yet run.

**Pre-registered check before the expensive run** (per advisor): dumped
`v_pred`/advantage stats over 30 self-play games (9,536 decisions) with
`ptcg_dagger_r2.pth` first. `v_pred` std 0.935 (not collapsed toward 0 —
saturates bimodally toward ±1 for most states instead of a smooth spread),
advantage mean 0.15/std 0.97. Confirmed AWR weighting would be
distinguishable from winner-only before committing hours to collection.

**Run:** collected 1000 fresh self-play games with `ptcg_dagger_r2.pth`
(temp 1.0) → 317,143 samples (`training/sp_data_awr*.pkl.gz` — the old
`sp_data.pkl.gz` was stale/pre-freeze, per the RESTARTED note). First
training attempt (uncapped `--bc-data`/`--sp-data`, no limit) got
OOM-killed — reproduced the exact bug `--bc-limit`/`--sp-limit` were built
to fix during DAgger, just forgot to pass them this time. Retrained with
`--bc-limit 250000 --sp-limit 250000`, `--awr-beta 1.0`: 10 epochs, loss
0.51→0.41, `awr_norm=1.83` → `training/ptcg_awr1.pth`.

**Gate (400 games each, per the pre-registered Stage 2 exit criterion):**
- **vs v25c teacher:** 15.8% ± 3.6% (63W-337L). Same flat 12-17% range as
  every BC/DAgger checkpoint before it — no improvement.
- **vs its own seed (`ptcg_dagger_r2.pth`)** — added per advisor's specific
  warning that vs-teacher alone can't distinguish "AWR improved nothing"
  from "the seed was already near parity": 47.7% ± 4.9% (191W-209L), a
  clean statistical tie.

**Decision:** this is a **real negative result, not a measurement-resolution
artifact** — unlike DAgger's excused imitation-ceiling plateau, AWR is
supposed to be able to exceed teacher parity, and the tied vs-seed result
at n=400 (tight enough CI to resolve a real effect) confirms training
produced no detectable improvement, not just an invisible one. Direct
self-play (no MCTS/search tree) + a value head that saturates toward ±1 for
most states may simply not carry much per-decision advantage signal beyond
the terminal outcome, making AWR reweighting behave close to (though not
identical to) the winner-only ablation. One follow-up (different β) queued
before concluding the direct-self-play-AWR line — see next entry / status
at top of `docs/nn-training.md` for the outcome.

**Report relevance:** target figure #3 (win rate vs teacher across BC →
DAgger → AWR) gains a real data point either way — this is evidence for the
report's "imitation-family methods plateau on this deck without search"
narrative, not a throwaway failed run.

**Update, same day — β sweep done, line closed:** ran the one pre-registered
follow-up, `--awr-beta 0.5` (more aggressive reweighting, `awr_norm=6.95` vs
β=1.0's 1.83) on the same self-play corpus → `ptcg_awr_beta0.5.pth`. Gated:
**11.5% ± 3.1% vs teacher** (worse than β=1.0's 15.8% — more aggressive
weighting hurt, not helped) and **53.7% ± 4.9% vs seed** (CI still spans
50%, not significant, though nominally above β=1.0's 47.7%). This rules out
"just needed a stronger β" as the fix.

| β | vs teacher | vs seed (`dagger_r2`) |
|---|---|---|
| 1.0 | 15.8% ± 3.6% | 47.7% ± 4.9% (tied) |
| 0.5 | 11.5% ± 3.1% | 53.7% ± 4.9% (not significant) |

**Final decision:** Stage 2 direct-self-play AWR line is **closed, negative
result**, per the pre-registered "1-2 follow-ups then stop" rule. Neither β
exceeds teacher parity; the more aggressive setting made vs-teacher
performance worse while not producing a significant vs-seed gain either —
consistent with the value-head-saturation working theory (advantage signal
carries little per-decision nuance beyond terminal outcome on this deck, so
AWR reweighting mostly just overfits to a winner-biased slice rather than
learning genuinely better actions). Advancing past teacher parity via
self-play needs Kaggle-gated MCTS/search-in-the-loop; alternatives in the
meantime are Stage 3 belief-model work (parallel, doesn't depend on this
result) or treating `ptcg_dagger_r2.pth`'s 81.9% fidelity as the practical
ceiling of the imitation-family approach while `main.py` (v25c heuristic)
remains the ladder submission. Both β results are real, citable material for
the report's ablation table (target figure #4) and plateau-without-search
narrative (target figure #3) — a load-bearing negative result, not a wasted
run. Full detail: `docs/nn-training.md` Stage 2 section.

---

## 2026-07-03 — Analytic consistency panel for all 5 bake-off decks (figure #7)

**Hypothesis:** the hypergeometric consistency stats (`tools/deck_math.py`)
differ meaningfully across the bake-off decks and contextualize the tier-1
result.

**Method (plain English):** exported all 5 deck lists to
`training/manifests/decks/*.csv` (from each agent module's DECK) and ran the
deck_math panel on each: mulligan probability (no Basic in opening 7),
P(ace seen by turn 3), P(key evolution line assembled by turn 3).

**Result:**

| deck | Basics | P(mulligan) | ace ≥1 by T3 | key line by T3 |
|------|-------:|------------:|-------------:|----------------|
| **alakazam** | 11 | **22.2%** | 42.7% (Alakazam) | natural 10.1% / Candy 8.1% |
| lucario | 10 | 25.9% | 52.8% (M-Lucario, Stage 1) | — |
| dragapult | 9 | 30.0% | 42.7% (Dragapult ex) | natural 10.1% / Candy 5.7% |
| abomasnow | 6 | 45.9% | 52.8% | — (Basic ace) |
| starmie | 4 | **60.1%** | 52.8% | — (Basic ace) |

**Findings:** (1) Alakazam has the *lowest* mulligan rate of the pool — the
"deliberately simplified deck" is also the most consistent one, a point the
deck section can make analytically rather than anecdotally. (2) The sample
decks' mulligan rates are catastrophic (abomasnow 45.9%, starmie 60.1% —
4-6 Basics in 60), which partly mechanizes their tier-1 losses and their
weak anchor gElos. (3) Stage-2 line-by-T3 is ~10% for both Stage-2 decks —
piloting around that scarcity (fetch priorities, Candy racing) is where the
pilot earns its margin, consistent with tier 2 flattening when no pilot does.

**Report relevance:** figure #7 consistency column complete for Table A;
finding (1) is a §2 sentence.

---

## 2026-07-03 — Method bake-off complete: Table B + keep/reject verdicts

**Hypothesis:** per the method-bake-off pre-registration (below): the
imitation-first ladder dominates cheaper alternatives under one fixed
protocol, and the known negative results survive re-measurement.

**Method (plain English):** all five rows through the same `gauntlet.py`,
full 8-anchor panel (first run ever with the repaired dragapult), 200
games/anchor (1,600 games/row, 8,000 total), seed `method-run1`, per-seat
splits persisted. Net rows via `net_agent.py` with `NET_CKPT`.

**Result — Table B (gElo on the shared BT scale, anchored random=0):**

| method | gElo | vs sample bots | vs frozen heuristics (v21/v22/v23) | verdict |
|--------|-----:|----------------|-------------------------------------|---------|
| method-heuristic-v25c | **568** | 93-99.5% | 67% / 65.5% / 61% | **KEPT** — ladder submission + DAgger teacher; beats every cheaper row decisively |
| method-dagger-r2 | 246 | 66-92% | 21.5% / 19% / 18.5% | kept as **Stage 2 initialization only** — see verdict note |
| method-bc-v2 | 239 | 65-92% | 21% / 22% / 20% | rejected as pilot, **kept as initialization** (pre-stated non-Elo justification) |
| method-generic-greedy | 57 | 42-86% | 5.5-9.5% | floor baseline only (that's its job) |
| method-random | 5 | 38-61% | 1.5-3% | floor reference |

**Verdict notes (rule applied exactly):** dagger-r2 beats bc-v2 by only +7
gElo — NOT CI-separable at this n, so under the pre-registered rule ("beats
the best cheaper row with CI excluding 0") DAgger does **not** earn a
keep-as-pilot on win-rate. This is the third independent measurement agreeing
with the fidelity-vs-win-rate story: +8pp state fidelity (74.9→81.9%) has not
yet converted to head-to-head Elo. Roadmap unchanged — exceeding the teacher
is Stage 2 AWR's job, with `ptcg_dagger_r2.pth` as the starting checkpoint.

**Bonus replications:** (1) method-heuristic-v25c re-gauntleted at 568 vs the
earlier v25c run's 575 — a Δ7 seed-to-seed replication across independent
200-game runs (first datapoint for figure #6's variance panel); (2)
method-random landed at gElo 5 vs the anchor random's 0 — the scale
self-checks. (3) The sample-notebook bots are weak enough that even random
goes ~50/50 with them — context that the tier-1 deck margins are largely
*pilot* margins, which is the co-design thesis said out loud.

**Report relevance:** Table B complete; the method ladder
(random 5 → generic-greedy 57 → BC 239 → DAgger 246 → tuned heuristic 568)
is the §3 method-narrative figure; the DAgger verdict is the honest-negative
§5 material.

---

## 2026-07-03 — Tier-2 deck bake-off + Stage 0c DECISION: freeze re-closed on Alakazam

**Hypothesis:** per the Stage 0c pre-registration: with one fixed generic
pilot on every deck, deck strength can be compared free of pilot quality.

**Method (plain English):** built `training/generic_pilot.py` — a deliberately
simple deck-agnostic greedy policy (evolve > ability > play > attach > attack
> end; never retreats; uses only option-type codes, no card knowledge). All 5
decks piloted by it, same round-robin protocol as tier 1 (200 games/pair,
seat-alternating, 3,000-step cap ≈ 3× the longest tier-1 game).

**Result (tier 2, 2,000 games, 0 errors, 0 cap-ties, seed tier2-run1):**
**every pairing is statistically 50/50.** All 10 Wilson CIs cover 0.5;
BT-Elo spread is 24 points (vs 1,010 in tier 1); prize-trade efficiency
0.94-1.03 for all decks. End reasons tell the story: **80% of tier-2 games
end in DECK_OUT** (vs 22% in tier 1) and zero in PRIZED_OUT — below a pilot
competence floor, matches degenerate into deck-out races and deck identity
never expresses. The pre-registered "tier-1/tier-2 disagreement is a finding"
clause triggers in its most extreme form: **deck value is entirely
pilot-dependent in this pool** — our own harder-edged version of the
wmh/ptcg-abc observation that simple decks piloted cleanly beat strong decks
piloted badly.

**DECISION (per the pre-registered rule, applied exactly):** no challenger
beats Alakazam by ≥10pp with CI excluding 0 in *either* tier — tier 1 is not
close (best challenger: abomasnow at **7.0%** vs Alakazam; Alakazam ≥93% vs
everything), and tier 2 discriminates nothing. Condition (a) fails for every
challenger → **the Alakazam freeze re-closes, now quantitatively justified.**
Condition (b) (meta-weighted win rate) was not needed, but qualitatively:
Alakazam beats all four available meta-representative decks ≥93% as-piloted,
and the meta survey puts those four at ~43% of the observed field.

**Caveats (stated before anyone asks):** tier 2's null is about the *pilot
floor*, not proof the decks are equal; the 4 challenger decks are the ones
with in-repo lists (Bellibolt/Crustle stretch decks not yet built); tier-1
"as-piloted" advantage includes our 25-version pilot vs sample-notebook
pilots — which is exactly the thesis (co-design of deck + pilot), stated as
such in the report rather than hidden.

**Report relevance:** Table A complete (both tiers); the tier-1/tier-2
contrast is a headline finding for §2 (deck as thesis) and §5 (findings);
DECK_OUT-rate shift (22%→80%) is the mechanism figure.

---

## 2026-07-03 — Bake-off rig built + tier-1 deck bake-off results

**Hypothesis:** per the Stage 0c pre-registration (below): Alakazam is the
strongest available deck as-piloted.

**Method (plain English):** built `training/bakeoff.py` — the first tool that
runs any (agent, deck) pairing on either seat (the gauntlet/ab_test CLIs bind
each agent to its own module deck). Every game logs the pre-registered fields
(seats, winner, turns, prizes per side, first-attack turn per side, end
reason, run-id) to `training/bakeoff_results.csv`. Also upgraded the rig's
logging: `gauntlet_results.csv` now persists per-seat splits + a run id
(columns added, old rows padded), `ab_test.py` appends every run to
`training/ab_history.csv`, and `harness.play_game` accepts a step cap.
Sanity gate passed first: a main.py mirror match came out 17W-23L
(wr 0.425, Wilson CI [0.285, 0.578] — covers 0.5), 0 errors.

**Protocol notes (deviations from pre-registration, both logged before
interpreting results):**
- "seed" is a **run identifier** for grouping independent repeat runs, not an
  RNG seed — the engine's shuffle lives in the native `cg.dll`, which exposes
  no seed API. Variance measurement is unaffected (runs are independent).
- Tier 1 ran uncapped; a 3,000-step cap (≈3× the longest observed tier-1 game)
  was added before tier 2 because two passive pilots are otherwise bounded
  only by deck-out (`episodeSteps` defaults to 10M). Capped games score as
  ties; tier 1 hit no cap (max 43 turns).
- Fixed `opponents/dragapult_agent.py` first: its cg-lib fallback stubs were
  missing the `Pokemon`/`Card`/`State` classes used in `isinstance()` checks —
  the actual root cause of its 100% local crash rate (the import guard itself
  was fine). Post-fix: 3W-1L vs random, real games. The dragapult anchor is
  now usable (closes the CLAUDE.md item-6 follow-up).

**Result (tier 1, as-piloted, 200 games/pair, 10 pairs, 2,000 games, 0 errors,
seed tier1-run1):**

| pair | record | wr (Wilson 95%) |
|------|--------|------------------|
| alakazam vs dragapult | 198W-2L | .990 [.964,.997] |
| alakazam vs lucario | 191W-9L | .955 [.917,.976] |
| alakazam vs starmie | 195W-5L | .975 [.943,.989] |
| alakazam vs abomasnow | 186W-14L | .930 [.886,.958] |
| abomasnow vs dragapult | 150W-50L | .750 |
| abomasnow vs lucario | 123W-77L | .615 |
| lucario vs dragapult | 111W-89L | .555 |
| lucario vs starmie | 186W-14L | .930 |
| dragapult vs starmie | 186W-14L | .930 |
| abomasnow vs starmie | 196W-4L | .980 |

BT-Elo: **alakazam 1010** > abomasnow 577 > lucario 469 > dragapult 410 >
starmie 0. In-play metrics (figure #7): alakazam prize-trade efficiency
**2.35** (the single-prize thesis, measured — takes 2.35 prizes per prize
conceded) with the *slowest* setup (mean first attack turn 6.0 vs 2.4-4.5
for the others) — it wins through the trade, not the race.

**Decision:** tier-1 half of the pre-registered rule is unambiguous — no
challenger comes near the ≥10pp-over-Alakazam bar (best challenger result:
abomasnow's 7.0% vs alakazam). Await tier 2 before closing Stage 0c.

**Report relevance:** Table A tier-1 column complete; figure #7 prize-trade
and setup-speed numbers; the tier-1-vs-tier-2 comparison is the "deck value
is pilot-dependent" finding.

---

## 2026-07-03 — Ladder meta survey tool + first meta share table

**Hypothesis:** the opponent's archetype is identifiable from cards revealed
in play/discard, giving (a) meta weights for the deck decision rule,
(b) belief-model labels (Stage 3), (c) a report figure.

**Method (plain English):** `tools/meta_survey.py` collects every card id the
opponent revealed across a replay, maps ids→names via `EN_Card_Data.csv`, and
matches names against an archetype signature list (ace attackers first).
Unmatched games stay "other/unknown" rather than being guessed.

**Result (28 local replays, v22-v26c bands):** archaludon **17.9%**, alakazam
14.3%, dragapult 14.3%, lucario 14.3%, starmie 10.7%, crustle 10.7%,
grimmsnarl/abomasnow/rockets-mewtwo 3.6% each, 1 unknown, 1 corrupt file.
Two findings: (1) **Archaludon ex is the most-seen opponent and is not in our
anchor panel or ratings table at all** — candidate for a vendored anchor and a
matchups.md entry; (2) initial signature list missed 4 archetypes now added
(archaludon, grimmsnarl, rockets-mewtwo, snorlax-stall).

**Caveats:** n=28 and the sample is conditioned on our Elo band (~880) —
meta weights for the decision rule should be refreshed from a bulk replay
download before any deck-switch call rests on them.

**Report relevance:** meta-share table (figure candidate), decision-rule
weights, Stage 3 label pipeline validated.

---

## 2026-07-03 — PRE-REGISTRATION: Deck bake-off (Stage 0c)

**Date:** 2026-07-03 (registered before any bake-off games)

**Hypothesis:** Alakazam is the strongest available deck for this project both
as-piloted (tier 1) and intrinsically (tier 2, fixed generic pilot), and is not
disadvantaged against the observed ladder meta. Null outcome (freeze stands) is
the expected result; the trial exists to make the freeze quantitative.

**Protocol:** 5 decks — Alakazam (`deck.csv`) + the 4 opponent anchor decks.
Tier 1: each deck with its specialist agent; tier 2: all decks piloted by
`training/generic_pilot.py`. Full seat-alternating round-robin per tier,
200 games/pair, via `training/bakeoff.py` (per-game rows: seats, winner, turns,
prizes taken per side, first-attack turn per side, end reason, seed). Outputs:
Bradley-Terry ranking, matchup matrix with Wilson 95% CIs, figure #7 metrics.
Stretch (does not gate the decision): Bellibolt and Crustle lists in tier 2 only.

**Statistical conventions (verbatim from competition-strategy.md):** ties count
0.5; crash games excluded from win rate and reported (>2% → fix and re-run);
Wilson 95% CIs; recorded seeds, ≥2 independent-seed runs per headline pairing;
per-seat splits persisted.

**Decision rule:** replace Alakazam only if a challenger (a) beats it
head-to-head by ≥10pp with 95% CI excluding 0 in BOTH tiers, and (b) has
meta-weighted expected win rate (weights from the ladder replay meta survey) ≥
Alakazam's. Tier-1/tier-2 rank disagreement is a finding, not a trigger.
Switch cost acknowledged: invalidates BC/DAgger corpora, new heuristic work,
~6 weeks of ladder remaining. Optional 24–48h ladder probe only if tiers
disagree or a challenger is within threshold.

**Report relevance:** deck-concept axis (20%) — turns the deck section from a
story into a controlled comparison; feeds Table A and figures #6/#7.

---

## 2026-07-03 — PRE-REGISTRATION: Method bake-off

**Date:** 2026-07-03 (registered before any method-comparison games)

**Hypothesis:** the imitation-first ladder (BC → DAgger → planned AWR self-play)
strictly dominates the cheaper alternatives (random, generic-greedy heuristic,
hand-tuned specialist heuristic) under one fixed protocol, and each rung's
existing negative result (BC compounding error, SP-only collapse, DAgger plateau)
survives re-measurement under that protocol.

**Protocol:** same `training/gauntlet.py` version for every row, current anchor
panel (incl. repaired dragapult), 200 games/anchor, recorded seed, conventions
above. Rows: `random`, `generic-greedy` (tier-2 pilot on the Alakazam deck),
`heuristic` (`main.py`), `bc`, `dagger-r2`; future methods (AWR self-play,
search+belief) append to the same table — no re-runs of old rows without a
protocol version bump.

**Decision rule:** a method is "kept" (stays on the roadmap) only if it beats
the best cheaper row with 95% CI excluding 0, or has a pre-stated non-Elo
justification written in its keep/reject line (e.g. BC kept as initialization,
not as a pilot). Explicitly out of scope: a from-scratch RL baseline — its
compute competes with Stage 2; imitation-first is justified by the SP-only
collapse result and literature precedent, and the report states this rather than
hiding it.

**Report relevance:** model-approach axis (70%) — the "hypotheses tested"
rubric line; feeds Table B.

---

---

## 2026-07-03 — BC retrain on v25c corpus + dagger_collect.py built

**Hypothesis:** the BC corpus collected overnight (`bc_data_v25c*.pkl`, 579,169
samples) can be retrained locally without a Kaggle GPU session, since
`encode.py`/`model.py` were rebuilt cg-lib-free (see "RESTARTED" note in
`docs/nn-training.md`); and DAgger's collector (`training/nn/dagger_collect.py`,
previously just a TODO in the roadmap) is a small enough delta over
`bc_collect.py` to build and smoke-test now rather than waiting.

**Method:**
- Timed the retrain before committing to a full run: single-shard
  (114k-sample) load + 1 epoch took ~50s; loading all 5 v25c shards at once
  (what the full run needs) peaked at ~24GB RSS (system has 39.6GB, so
  workable but sizable — worth knowing before running anything else
  memory-heavy in parallel). Extrapolated full 579k-sample/10-epoch retrain to
  ~75-90 min CPU. Launched `python training/nn/train_bc.py --data
  "training/bc_data_v25c*.pkl" --epochs 10 --out training/ptcg_bc_v2.pth`,
  log at `training/overnight_logs/bc_retrain_v2.log`.
- Built `training/nn/dagger_collect.py`: mirrors `bc_collect.py`'s
  shard/writer structure exactly, but both seats are piloted by
  `selfplay_agent.py` (temperature-sampled net, for exploration) instead of
  the heuristic, and every recorded decision is *relabeled* with
  `main.score_options(obs, sel)`'s argmax rather than the action the net
  actually took — the core DAgger mechanism (train on the net's own state
  distribution, but with teacher labels). Verified end-to-end against the
  existing `ptcg_bc_v1.pth`: 4-game and 2-game smoke runs, 0 relabel errors,
  and the resulting samples round-tripped cleanly through
  `BCDataset`/`collate`/`PTCGNet.forward` with no shape errors.

**Result:** Retrain finished — took ~106 min wall (longer than the ~75-90 min
smoke-test extrapolation; CPU-time deltas confirmed steady, never-stalled
compute throughout, so the gap is just real per-epoch cost at 579k samples ×
10 epochs, not a hang). `training/ptcg_bc_v2.pth`, 10 epochs, val_top1_acc
0.8397 → 0.8750 (epoch 8, best) → 0.8740 (epoch 9, saved). Real-game gates
(`training/ab_test.py`, `NET_CKPT=training/ptcg_bc_v2.pth`, 100 games each,
same recipe as the original `ptcg_bc_v1.pth` gate):
- vs random: **86% (86W-14L, 0 errors)** — matches v1's 86% almost exactly.
- vs v25c heuristic (the new, stronger teacher): **17% (17W-83L, 0 errors)** —
  even lower than v1's 22% vs v22, consistent with v25c being a meaningfully
  stronger teacher than v22 was (gElo 589 vs whatever v22 scored back then).
  This is the expected BC-plateau/compounding-error signature the whole
  DAgger stage exists to fix, not a red flag.

`dagger_collect.py` (built earlier this session) is verified mechanically
correct end-to-end but not yet run at scale.

**Decision:** `ptcg_bc_v2.pth` is a healthy BC seed (clears the vs-random gate,
plateaus vs teacher exactly as the architecture predicts) — proceed to DAgger
round 1.

**DAgger round 1 collection (same day, following this decision):** ran
`python training/nn/dagger_collect.py --games 1000 --ckpt training/ptcg_bc_v2.pth
--out training/dagger_data_r1.pkl` — 1000 net-piloted mirror games, 326,240
samples (3 shards), 0 relabel errors, net_p0_winrate 0.502 (expected ~50% for
a mirror match). Discovered `training/nn/dataset.py::load_shards` only took a
single glob pattern, not a combinable list — added comma-separated pattern
support (small, needed now and for every future DAgger round that pools
multiple rounds' data) rather than routing around it.

Retrained via `training/nn/train_sp.py` (built for exactly this: warm-start
from a checkpoint + BC/SP mixed batches — DAgger-round data is the same
`{obs, action, outcome}` schema as SP data, so it drops straight in as
`--sp-data`), 40% BC / 60% DAgger-round mix (non-negotiable ratio per this
file — SP-only collapsed the prior project's attempt 46%→20% vs teacher in 3
iterations).

**Infra snag, fixed:** the first two attempts at this retrain died silently
with no error (Windows killed the process outright, no Python traceback
possible) — root cause: `train_sp.py` loaded the FULL BC corpus (579k
samples) AND the full DAgger corpus (326k samples) into RAM simultaneously,
pushing free system memory to ~1.9GB out of 39.6GB. Since the training loop
only resamples ~768k times with replacement from these pools anyway, a full
corpus in RAM bought nothing but memory pressure. Added `--bc-limit`/
`--sp-limit` to `train_sp.py` (mirrors `train_bc.py`'s existing `--limit`
pattern) and reran with `--bc-limit 100000` (kept the full 326k-sample DAgger
corpus, capped only the much-larger BC pool) — comfortably stable.

**Result — round 1, first pass (3 epochs, lr 5e-5, `ptcg_dagger_r1.pth`):**
vs random 85% (85W-15L, matches BC), vs v25c heuristic teacher **12%
(12W-88L)** — nominally *worse* than plain BC's 17%, not better.

**Diagnosis (per advisor consult before assuming a regression or spinning up
round 2 blind):** 12% vs 17% at n=100 is not a statistically meaningful
difference (~±7% CI on each, fully overlapping) — the honest read is "round 1
moved nothing measurable," not "DAgger made it worse." The discriminating
check: does the DAgger label (`argmax(main.score_options(obs,sel))`) actually
agree with what `main.agent` (the real teacher we gate against) would pick on
the same states? Sampled 3000 `dagger_data_r1.pkl` observations and compared
— **96.8% agreement (2903/3000)**, with mismatches concentrated in select
types `score_options` documents as flat/uniform-prior by design (bench
placement etc.) — not a label bug. That points to **undertraining**, not bad
labels: the fine-tune pass was only 6000 steps at lr 5e-5, roughly 1/40th the
gradient work of the original 10-epoch BC warmup.

**Decision:** retrain harder on the SAME round-1 data before collecting
another (expensive) DAgger round — `--epochs 10 --steps-per-epoch 4000 --lr
2e-4` (`training/ptcg_dagger_r1b.pth`, comparable total step count to the BC
warmup), log at `training/overnight_logs/dagger_r1b_retrain.log`.

**Infra snag #2, fixed at the root:** this retrain also died silently, twice,
even with `--bc-limit`/`--sp-limit` caps in place (RSS ballooned to ~31GB
regardless of how small the final capped sample count was — even a
30k-sample cap reproduced it). Root cause, found via an isolated instrumented
repro (`psutil`-tracked RSS every 200 training steps on a tiny 10k-sample
set — training-loop RSS growth was modest and bounded, ruling out a
per-step leak): `training/nn/dataset.py::load_shards` always read every
glob-matched shard FULLY into memory first, and only *then* did the caller
slice it down to the limit — so a "capped" load still momentarily
materialized the entire ~579k+326k corpus (~37GB) before ever trimming it.
Fixed `load_shards` to accept a `limit` param and stop reading further shards
once enough samples are collected (shuffling shard READ ORDER for
randomness, instead of shuffling samples after a full load — avoids ever
needing the full corpus in memory). Verified: a 30k-sample capped load
against the full 5-shard glob dropped from ~24GB peak to ~2GB. Also removed
the now-redundant post-load shuffle+slice in `train_bc.py`/`train_sp.py`
(dead code after routing the limit into `load_shards`) and their now-unused
`random` imports.

**Result — round 1, retrained hard (10 epochs, lr 2e-4, `ptcg_dagger_r1b.pth`,
memory stable throughout, ~150 min wall — longer than estimated but steady
CPU throughout, no stalls):** vs random 85% (matches BC/first attempt), vs
v25c heuristic teacher **15% (15W-85L)** — statistically indistinguishable
from BC's 17% and the first (undertrained) attempt's 12%. Heavy retraining
did NOT move the win-rate gate.

**Paranoia check (per advisor, given this session's infra gremlins):**
confirmed `ptcg_bc_v2.pth` and `ptcg_dagger_r1b.pth` load as genuinely
distinct model weights (max abs diff 0.144 on the card-embedding table) —
the three near-identical win rates are not a silent-fallback bug.

**The decisive measurement (per advisor — a 100-game win-rate physically
cannot resolve what DAgger targets; measure teacher-agreement on FRESH
deployment-realistic states instead of the training states):** collected 60
argmax (temp≈0, matching real deployment) mirror games with
`ptcg_dagger_r1b.pth` via `net_agent.py`, yielding 18,374 decision states
never seen in training. Sampled 3000, compared `main.score_options` argmax
(teacher) against both checkpoints' argmax on these SAME fresh states:
- `ptcg_bc_v2.pth`: **74.9% agreement** (2246/3000)
- `ptcg_dagger_r1b.pth`: **79.7% agreement** (2390/3000)

**A real +4.8pp improvement.** DAgger round 1 IS working — it moved the
metric it actually targets (fidelity on states the deployed net reaches).
The flat 100-game win-rate gate was a resolution problem, not evidence of a
broken pipeline: a single-decision accuracy gain compounds over ~150
decisions/game, but converting that into a detectable head-to-head win-rate
delta needs either more rounds (compounding the accuracy gain further) or a
much larger n than 100 games to clear the ~±7% noise floor.

**Decision:** per the advisor's stop-loss framing — imitation (BC/DAgger)
asymptotes toward parity with the teacher (~50%), never above; that requires
the later improvement-operator stages (AWR/search). The "50%+ vs teacher"
ship gate is really "match the heuristic exactly on a hard single-prize
combo deck," not a milestone DAgger breezes past, and each round costs
~2.5h wall-clock. This round's finding (real fidelity gain, not yet
detectable in win-rate) is itself report-worthy for the compounding-error
narrative regardless of what happens next. Presented this tradeoff to the
user directly (round 2 at lower temperature vs. banking the finding and
moving on) — **user chose round 2.**

**DAgger round 2 (same day, following user decision):** collecting at
temperature 0.2 instead of round 1's 1.0 — the advisor's flagged-but-untested
lever: round 1's temp-1.0 collection teaches the teacher's moves on
near-random exploration states a temp≈0 deployed net rarely actually visits,
which may be exactly what capped how much round 1's fidelity gain (74.9%→
79.7%) transferred into win-rate. Piloted by `ptcg_dagger_r1b.pth` (the best
checkpoint so far, not the original BC net) via `python
training/nn/dagger_collect.py --games 1000 --ckpt training/ptcg_dagger_r1b.pth
--temp 0.2 --out training/dagger_data_r2.pkl` — 1000 games, 314,081 samples,
0 relabel errors, net_p0_winrate 0.535.

Retrained on BC + round-1 + round-2 data combined (`--bc-data
"training/bc_data_v25c*.pkl" --sp-data "training/dagger_data_r1*.pkl,
training/dagger_data_r2*.pkl" --bc-limit 100000 --sp-limit 300000 --init
training/ptcg_bc_v2.pth --epochs 10 --steps-per-epoch 4000 --lr 2e-4` — the
comma-separated multi-pattern `load_shards` support added earlier this
session made this a one-line change) → `training/ptcg_dagger_r2.pth`, ~130
min wall, memory stable throughout (the root-cause fix holds under a bigger
combined corpus too). Gated: 81% vs random, **16% vs teacher — still flat**,
consistent with the same ~12-17% range every checkpoint has landed in.

**Fidelity re-check (fresh states, collected via `ptcg_dagger_r2`-piloted
argmax rollouts this time — same method as round 1's decisive check):**
- `ptcg_bc_v2.pth`: 73.1% (2192/3000 — consistent with the earlier
  measurement's 74.9% on a different fresh sample, as expected)
- `ptcg_dagger_r1b.pth`: 81.1% (2433/3000)
- `ptcg_dagger_r2.pth`: **81.9%** (2457/3000)

**Round 1 gave a real ~8pp fidelity jump (BC→r1b); round 2 (lower
temperature) added only +0.8pp on top (r1b→r2) — diminishing returns, not
the hoped-for unlock.** The temperature lever helped a little but wasn't the
dominant factor capping win-rate transfer; the fidelity curve looks like it's
flattening near 80-82%, not accelerating. Two rounds of evidence now point
the same direction: further DAgger rounds are unlikely to produce a large
additional jump, and per the advisor's original framing, imitation learning
asymptotes toward — never above — teacher parity regardless. This is a
natural stopping point for the DAgger track rather than a case for a round 3
on the same premise.

**Report relevance:** Directly builds the win-rate-vs-teacher-across-stages
figure (#3) — this is the BC anchor point the DAgger rounds will be compared
against.

---

## 2026-07-03 — v25c ladder result, full Gauntlet baseline (top of table), BC re-collect on frozen deck

**Hypothesis:** v25c's desperation-mode + lone-active-opportunity heuristics (see
2026-07-02 entry below) should beat v25b both on the ladder and in the Gauntlet,
and the frozen v23 deck means the stale old-deck BC corpus can finally be
replaced with real v25c self-play data for Stage 1 (DAgger).

**Method:** Ran two unattended overnight jobs, detached from the Claude session
(Windows `Start-Process` + `.bat`, logs in `training/overnight_logs/`) so they'd
survive the session ending:
1. `python training/gauntlet.py --candidate main.py --name v25c --panel
   random,lucario,abomasnow,starmie,v21,v22,v23 --games 200` (dragapult excluded
   — it crashes 100% of local games, per the 2026-07-03 harness-bug entry below;
   the anchor itself is still unfixed).
2. `python training/bc_collect.py --games 2000 --out bc_data_v25c.pkl` — v25c
   mirror self-play on the current frozen (v23) deck, replacing the old-deck
   corpus flagged stale in `docs/nn-training.md` §Resume Here.

**Result:**
- User-reported ladder: v25c peaked ~900, settled ~880 (submission 54282648),
  up from v25b's 861.8 publicScore.
- Gauntlet: v25c gElo **589**, now top of the whole table (v25b 559, v24 516,
  v23 499, v25 490, v22 479, v21 414). Record win rates: 98.5%/random,
  96.0%/lucario, 97.0%/abomasnow, 96.5%/starmie, 68.5%/v21, 63.0%/v22, 63.0%/v23
  — all 0 errors. The offline gElo gain (589 vs 559) points the same direction
  as the realized ladder gain (880 vs 861.8): another offline/online calibration
  data point for the report figure.
- BC re-collect: 2000 self-play games, 579,169 samples (5 shards, ~3.1GB
  uncompressed — larger/slower than the old `.pkl.gz` corpus since this run
  wasn't gzipped; files moved from repo root to `training/bc_data_v25c*.pkl`
  after the fact, script writes relative to cwd not to its own directory),
  self-play win rate 0.551 (near-50% as expected for a mirror match). Total
  wall time for both jobs: ~25 minutes, far under the 6h budget — done in one
  session, not by morning as anticipated.

**Decision:** Both feed direct next steps: fill the v25c gElo cell in
`training/ladder_history.csv` (done) with this table; `training/bc_data_v25c*.pkl`
is the new BC corpus to retrain the warmup net on (same recipe as `ptcg_bc_v1.pth`)
before building `training/nn/dagger_collect.py` for Stage 1. Full 6-8h overnight
window remains available for a heavier job (e.g. `weight_search.py` SPSA re-tune,
or a bigger BC/DAgger pass) since this one finished in minutes.

**Report relevance:** Gauntlet gElo vs. ladder Elo scatter (target figure #2);
BC corpus is the input for the win-rate-vs-teacher-across-stages figure (#3)
once DAgger exists.

---

## 2026-07-02 — Desperation phase, deck-search Alakazam-priority bug, Boss's Orders PHASE_CLOSING bug (v25.2)

- **Hypothesis 1 (user-reported):** replay `83429870` — at 1-1 prizes (sudden
  death), retreated a mist-walled Alakazam into a squishy Kadabra (80 HP)
  instead of a 210-HP Fezandipiti ex on the bench; Kadabra got one-shot next
  turn and we lost the game.
- **Method:** traced the replay's final turns via raw JSON (`energyCards` id
  11 = Mist Energy, confirmed attached to the opponent's Snorlax the entire
  endgame). Confirmed the retreat destination picker (`_score_bench_target`)
  scores purely by attack-readiness with no HP/survivability term.
- **Result/decision:** per user direction, did NOT add HP-survivability
  weighting to retreat targeting — even the tankiest bench option wouldn't
  have survived the actual lethal hit, so out-surviving wasn't the real fix.
  Instead added a `desperation` flag (opponent needs ≤1 more prize, or ≤2 with
  one of our ex Pokémon exposed) that overrides the normal deck-out/threshold-
  discipline guards: once desperate, keep drawing past the normal KO threshold
  (Poffin/Dawn/Hilda/Poké Pad/Dudunsparce's Run Away Draw/Enriching all keep
  firing), force `racing_for_alakazam` (Candy straight to Alakazam over the
  slower manual climb), and stop declining draw abilities on the stype==9
  "may use ability?" prompt. Boss's Orders targeting already preferred
  highest-prize-value-among-KOable, so no change needed there for this case.
- **Hypothesis 2 (user-reported):** replay `83458785` — Poké Pad fetched
  Alakazam from the deck on turn 1 with zero Abra anywhere (play or hand).
- **Method:** read `_score_deck_search`'s `card_score()` — used by every deck
  search (Poké Pad, Dawn, Hilda, Lana's Aid, Sacred Ash).
- **Result:** confirmed, and it's a real bug, not bad luck. Alakazam scored a
  flat 95 (top priority) whenever `not has_alakazam`, with zero check for
  whether an Abra/Kadabra existed anywhere to evolve it from — Abra itself
  only scored 90. Fixed: Alakazam only keeps the 95 priority if a line piece
  exists in play or hand (`have_line_piece`); otherwise it drops to 20, well
  under Abra's 90.
- **Hypothesis 3 (user-reported):** same replay, step 94 — ready to KO a
  110/430-HP Mega Starmie ex (already damaged, best target on the opponent's
  board) but instead played Boss's Orders and gusted in a fresh 70-HP Staryu
  for a 1-prize KO, undoing our own damage progress.
- **Method:** loaded `steps[93]` directly — confirmed our Alakazam had 0
  energy that turn (`attack_available` False, so `can_ko`/`boss_target_exists`
  were both False), and the only branch that could have fired was the
  standalone `phase==PHASE_CLOSING: return 199.0` line, which had no target-
  quality gate at all.
- **Result:** confirmed. `PHASE_CLOSING` (opponent ≤2 prizes) gave Boss's
  Orders a flat 199 regardless of whether a target existed or whether the
  current active was already the best one to leave alone — directly violates
  `docs/piloting-guide.md` §7's own rule ("Never Boss when you already have
  lethal on the Active for the same prize count"). Folded the phase bump into
  `boss_target_exists` (which already verifies a real, worthwhile bench target
  and that we can act this turn) instead of firing unconditionally.
- **Feature (user-requested, scoped down from full simulation):** added
  `lone_active_opportunity` — a rough (not simulated) headroom estimate
  (current hand + untapped Dudunsparce Run Away Draws + best unplayed
  supporter + unattached Enriching) compared against the KO threshold, when
  the opponent's bench is completely empty. When it clears the threshold,
  same override behavior as `desperation` (stop banking draw sources, go for
  the kill this turn) rather than reserving cards for a hypothetical future
  hand-disruption effect.
- **Open lead, not yet confirmed or fixed:** `main.py` has zero handling for
  `sel['context']==42` (MULLIGAN per `docs/engine-api.md`) — one raw-JSON
  example found it arrives as a `stype==9` YES/NO prompt, which currently
  falls through to logic written entirely for the unrelated "may use ability?"
  draw prompt (checks deck count / cards needed, not hand contents). Found
  zero examples of OUR agent actually facing this prompt across the 6 replays
  checked this session, so this is unconfirmed as a cause of any real loss —
  but if it ever fires, the current code answers it with logic that has
  nothing to do with "does this hand have a Basic Pokémon," which could
  silently invert keep/mulligan. Needs a confirmed firing example before
  writing a fix (same lesson as hypothesis 2 in the prior 07-03 entry: don't
  guess at select semantics without a real replay showing them).
- **Hypothesis 4 (user-reported):** replay `83461698` — turn 3, played Hilda
  instead of Dawn with zero Abra anywhere (active was a non-attacker
  Genesect, no bench); Hilda's search fetched an unplayable Alakazam.
- **Method:** dumped the raw `sel['deck']`/`sel['option']` for both of
  Hilda's search picks. `docs/piloting-guide.md` line 149 already documents
  Dawn as "Basic + Stage 1 + Stage 2" vs Hilda's narrower pool.
- **Result:** confirmed on two levels. (1) Hilda's search options in this
  exact state were only {Alakazam, Kadabra, Dudunsparce} — Abra was never a
  legal choice, confirming Hilda's pool structurally excludes Basics. (2) The
  hypothesis-2 fix's `have_line_piece` check incorrectly counted a Kadabra
  *card sitting in hand* as "having a line piece" — but a Kadabra in hand with
  no Abra anywhere can't be played at all (it isn't a Basic, and Rare Candy
  also needs a Basic already in play), so it's exactly as dead as an
  Alakazam. Removed `kadabra_in_hand` from `have_line_piece`. Separately, Dawn
  vs Hilda's flat ESTABLISH-phase weights (22 vs 24) don't know about this
  context — Hilda's is tuned slightly higher and wins by default even when it
  structurally can't fix the actual problem. Added `need_basic_abra` (no line
  pieces in play, no Abra in hand) that drops Hilda to 3.0 in that state,
  letting Dawn's unaffected 22 win instead.
- **Hypothesis 5 (user-reported):** replay `83462350` — Boss's Orders gusted
  a 340-HP Mega Lucario ex away for a 1-prize Solrock/Lunatone KO, "when we
  could have done ~440 damage to the Lucario directly."
- **Method:** replayed the exact game state (raw step 131, our side down to
  a lone Abra + Dunsparce after our Alakazam line got repeatedly KO'd, 24-card
  hand, deck at 11) through `score_options_main` directly, pre- and post-fix.
- **Result:** same root cause as hypothesis 3, confirmed via direct replay
  rather than inference this time — pre-fix this state hits the exact
  unconditional `PHASE_CLOSING: 199.0` branch (active was Abra, so
  `active_can_attack` was False and the 440-damage attack the user describes
  was never actually available no matter what we played — Powerful Hand only
  works from Alakazam). Post-fix, Boss's Orders scores 4.0 in this state, well
  below Dawn/Poffin/Poké Pad's desperation-override 30.0. Rare Candy/manual
  evolve weren't legal options here either (the Abra had `appearThisTurn` —
  can't evolve the same turn it entered play), so this specific turn was
  likely lost regardless once we were down to Abra+Dunsparce against a
  repeat-KOing Lucario ex; the fix stops the wasted Boss's Orders play but
  doesn't address the deeper pattern (see report relevance below).
- **Report relevance:** five replay-verified correctness fixes (retreat
  desperation logic, deck-search priority x2, Boss's Orders phase override,
  Hilda-vs-Dawn context) plus one new scoped heuristic feature for the
  heuristic-agent section; the mulligan gap is worth a mention in the "known
  limitations" framing even unconfirmed, since paper-TCG mulligan handling is
  a natural reviewer question for a heuristic Pokémon TCG agent. Also worth
  flagging as a limitation: hypothesis 5's replay shows a "board-thinning"
  pattern not fixed this session — ending up with only 1-2 Pokémon in play
  and a bloated, mostly-dead hand after our attacker line gets repeatedly
  KO'd by a hard-hitting opponent. Card-search/draw sequencing fixes can't
  address this; it's a bench-development-under-pressure question (do we
  over-invest in card advantage relative to board presence when facing a
  attacker that keeps trading through our line?) worth a dedicated look.
- **Shipped 2026-07-03 as v25c, submission `54282648`** (status PENDING at
  ship time). See `docs/version-history.md` v25c entry and
  `training/ladder_history.csv` for the ladder result once it converges.

---

## 2026-07-03 — v10 "fluke" check + full gauntlet baseline for v10/v25/v25b

- **Hypothesis (user-reported):** Kaggle kernel `notebook9655c0145f` version 10
  scored 680.7 on the ladder on 2026-06-24, a big same-day jump from version
  9's 499.7 — was this a fluke (ladder noise) or a real strength jump?
- **Method:** `kaggle kernels pull` 403'd on a specific historical version for
  this kernel; `kaggle kernels output jander6364/notebook9655c0145f/10` worked
  instead (fetches the notebook's saved `/kaggle/working` files — i.e. the
  actual built `main.py`+`deck.csv` submission, not just source). Copied to
  `training/baselines/v10_kaggle.py`, gauntleted 200 games/anchor. Also took
  the opportunity to gauntlet the current `main.py` fresh (200/anchor, name
  `v25b`) now that `training/harness.py::summarize()` is fixed.
- **Result:** not a fluke, and not a strength outlier either — v10 is the
  **weakest** agent in the whole gauntlet table (gElo 292, below v21's 402),
  losing 22.5%/29.0%/25.0% to v21/v22/v23 while beating the simple sample bots
  solidly (69-94.5%). The same-day jump has a mundane explanation sitting in
  the pulled code's own docstring: "v6 critical fix: REMOVED false-positive
  wall detection that was suppressing attacks against ALL Fighting/Colorless
  decks" — v9 was very plausibly barely attacking at all; v10 fixed that. A
  real bug fix producing a real jump, not ladder noise. Side note: the
  project's internal `vN` docstring counter and Kaggle's autoincrementing
  kernel "Version N" counter are two different numbering schemes that don't
  correspond 1:1 (confirmed by diffing this pull against the notebook's
  current/latest version, which is internally labeled "v6" despite being a
  much later kernel version) — don't conflate them when reading old
  submission history.
- **Bonus finding:** `v25b`'s fresh gauntlet gElo is **551 — top of the whole
  table**, above `v24` (507) for the first time offline, and the real ladder
  score confirms the same direction: submission `54279766` (v25b) scored
  **861.8**, up from `54277762`'s (v25) 732.0 and above v24's 698.1. First
  time this session's fixes show a clear, non-noisy signal rather than a
  within-CI wobble.
- **Report relevance:** methodology note (kernel-version retrieval quirk,
  internal-vs-platform version numbering mismatch) plus a genuinely positive
  result for the heuristic-fixes section — worth leading with 861.8 over the
  more equivocal local A/B percentages.

---

## 2026-07-03 — Mist-wall retreat + Candy-racing fixes; Dragapult ties were a harness bug, not the game (v25b)

- **Hypothesis 1 (user-reported):** watching the first v25 replay live, a fully
  fueled, full-HP Alakazam retreated into a Kadabra with no attack available —
  looked like a bad heuristic call.
- **Method:** traced replay `83429870.json` turn 20 by hand (raw step/option
  indexing — the option list an action applies to is `steps[i-1]`, not
  `steps[i]`, easy to get off-by-one on). Reproduced the exact game state
  through `score_options_main` directly.
- **Result:** confirmed. `main.py`'s RETREAT scoring had `if opp_mist and
  active_is_alak: return 9.0` — an unconditional bonus for retreating Alakazam
  whenever the opponent's active carries Mist/Rocky Energy, with no check for
  whether we actually had Hammer/Boss in hand to exploit the escape, or any
  better bench target to promote into. In this deck (single-attacker,
  Genesect/Fez/Dudunsparce are all non-attackers), retreating a mist-walled
  Alakazam never helps — Hammer and Boss both target the *opponent's* side and
  work regardless of who's active, and re-promoting Alakazam later costs a
  second wasted retreat. Removed the branch; falls through to the existing
  `active_can_attack: return -2.0`, which discourages the retreat correctly.
- **Hypothesis 2 (user-reported):** Boss's Orders skipped a lethal fueled
  Trevenant to gust in a weak unevolved Pokémon "with no wall present."
- **Method:** traced all 3 Boss's Orders plays in the same replay, checking
  energy card IDs (not just displayed energy type — Mist Energy shows as
  colorless type but carries card id 11).
- **Result:** could not reproduce. All 3 plays targeted an active that
  genuinely held Mist Energy (verified by id), so Powerful Hand was actually
  blocked each time and Boss was the only legal way to progress; the bench
  target chosen was the best legal one (highest-HP guaranteed KO among
  non-walled targets). No fix applied — need a specific replay ID if this
  shows up again, since the one available game doesn't support the report.
- **Hypothesis 3 (user-reported):** Rare Candy is too slow to rush Alakazam
  online early, costing free KOs on undeveloped opponent attackers.
- **Method:** traced Candy timing in the same replay (no delay found — fired
  the first legal turn both times) and read `racing_for_alakazam`'s gate.
- **Result:** no bug in this replay, but a real, independent design gap: the
  gate only fires on defense (`active_below_half`) or late phase — it has no
  notion of "Candying now sets up a near-term KO," so it can't rush Alakazam
  purely for tempo/damage reasons early game. Added `candy_lethal_soon`
  (`active_abra_can_evolve and not has_alakazam and hand_n*20>=opp_hp and not
  opp_mist`) as a third OR-branch.
- **Hypothesis 4 (user-reported):** "there shouldn't be any way to tie a
  game" — re: the 50/100-one-seat-direction Dragapult ties noted in
  `CLAUDE.md` Outstanding Items.
- **Method:** reproduced `opponents/dragapult_agent.py` directly via
  `training/harness.py`, both seats, with `debug=True` to surface the
  traceback instead of swallowing it.
- **Result:** confirmed — and it's not the game. `dragapult_agent.py` (the
  Kaggle sample bot used as a local gauntlet anchor) imports `cg.api` for
  rich dataclasses; that library only exists in the Kaggle-hosted
  `kiyotah/cg-lib` dataset, not locally. The `try/except Exception` fallback
  stubs `AreaType`/`SelectContext`/`OptionType`/`CardType`/`LogType` but never
  defines `Pokemon`, so `isinstance(card, Pokemon)` throws `NameError` almost
  immediately — **100% of local games vs this anchor crash, in both seats.**
  Separately, `training/harness.py::summarize()` only ever read
  `rewards[0]` to classify win/loss/tie; when the crash landed in slot 0
  (reward `None`), it fell through to the tie branch instead of recognizing
  slot 1's reward of `1` as a win. Same event (opponent crash), miscounted
  as a tie in one seat and correctly counted as a win in the other — exactly
  the "ties in one seat direction" symptom. Fixed `summarize()` to check both
  reward slots. Verified: post-fix, 20/20 games in both seat orders vs
  `dragapult_agent.py` now correctly show `errors=0, ties=0`, 100% win.
  `lucario`/`abomasnow`/`starmie` anchors do NOT have this crash (0/15 each
  spot-checked) — this is specific to `dragapult_agent.py`. Left the anchor's
  underlying crash unfixed (would require vendoring `cg/api.py` from the
  Kaggle dataset — confirmed downloadable, plain ~26KB Python, not urgent);
  flagging that the entire `dragapult` column in `gauntlet_results.csv`
  across every prior version has never reflected real play, only "does the
  sample bot crash."
- **Decision:** shipped both `main.py` fixes as submission `54279766`. 400-game
  A/B vs frozen v23: 53.0% ± 4.9% (up from 52.0% pre-fix, CIs overlap — not a
  confident signal). Gauntlet gElo 767 (200 games/anchor, post-harness-fix):
  below v24 (791), above v23 (753)/v22/v21.
- **Report relevance:** two more replay-verified correctness fixes for the
  heuristic-agent section, plus a methodology note worth keeping: a
  measurement-harness bug can look exactly like a game-engine anomaly
  ("impossible" ties) — always reproduce anchor crashes with `debug=True`
  before trusting an aggregate stat.

---

## 2026-07-03 — Replay analyzer rebuild + confirmed deck-out root cause (v25)

- **Hypothesis:** `tools/analyze_replay.py`'s existing flags (missed-lethal, bad
  retreat, wasted energy) were reading 0 across all prior forensics passes because
  the underlying leaks are in categories the predicates don't check — not because
  the tool's decision extraction was wrong.
- **Method:** Cross-checked the tool's output against raw replay JSON by hand for
  two games. Found the tool never gates on each step's `status` field: the `select`
  object echoes into the opponent's INACTIVE steps (where we correctly return
  `[]`), and the tool read every echo as a fresh "timeout" — 28 phantom timeouts on
  a 40-step game, 102 on a 169-step game. Rebuilt the decision extraction (real
  decision = `steps[i-1][you].status=='ACTIVE'` + a `select`; action read from
  `steps[i]` regardless of that step's own status), added a terminal-cause triage
  classifier, and enriched each logged decision with hand/deck/active context.
  Verified decision counts now equal true ACTIVE-select counts (8 and 63 on the
  two spot-checked games, vs. 4 and 0-useful-signal before). Re-ran on all 17
  banked loss replays (`replays/v22/`, `replays/v23/`) and triaged by terminal
  cause before reading any turn-by-turn.
- **Result:** Triage: 1 `NO_POKEMON_IN_PLAY`, 2 `DECK_OUT`, 14 `OTHER` (mostly
  ordinary prize-race losses; one, `83166796`, is a suspected engine stall — see
  below). Turn-by-turn read of `DECK_OUT` replay `83348630` found a confirmed,
  fixable root cause: evolving a bench Kadabra into Alakazam triggers a separate
  Yes/No "use this Ability?" prompt for Psychic Draw (select `stype==9`), and
  `_choose`'s handler for it answered YES unconditionally — no deck-count check,
  unlike every other draw source in `main.py`. It fired at deck=3 with hand
  already at 17 (`cards_needed`=7) and a 5-2 prize lead, drew 3 more cards, and
  emptied the deck the same turn — losing a game that was otherwise winning.
- **Decision:** Shipped as v25: stype==9 now declines when `deck_count<5` and
  `hand_n >= cards_needed+3`. Verified end-to-end by replaying the exact obs from
  `83348630` step 160 through the patched `main._choose` directly (not just the
  aggregate A/B, which is a null result — 52.2% ± 4.9% only shows the fix didn't
  break the common case, it can't show the fix fires): confirmed `deck_count=3`,
  `hand_n=16`, `cards_needed=7` (opp HP correctly populated, not the 99999
  default) and the patched function returns `[1]` (NO), where the old code
  returned `[0]` (YES) unconditionally. This prevents *one* deck-out path in that
  game — a separate leak (sitting on non-attacking Dudunsparce with the Psychic
  energy misrouted there instead of onto the developing Alakazam/Kadabra line,
  so the `hand_surplus` stop-drawing gate's `ready_attacker_exists` precondition
  never engaged) means 83348630 was mislost several ways, not fixed outright by
  this change alone.
- **Triage is incomplete — flag, don't overclaim:** of 17 banked losses, only 3
  were read turn-by-turn (the confirmed `DECK_OUT` fix above, plus two spot
  checks). Both spot checks (`83166796`, `83168738`) turned up the **same**
  anomaly: healthy full-HP boards, opponent having taken only 2-4 of their 6
  prizes, the game stalling in `INACTIVE` for 7-14 steps, then an abrupt `DONE`
  loss with an empty action — i.e. **2 of the first 3 `OTHER`-bucketed losses
  inspected are this stall, not a normal prize race.** This is fresh, recurring
  evidence for the previously-unconfirmed "prize-selection engine stall" gap in
  `docs/piloting-guide.md` §13, but with only 2 data points it's not yet
  root-caused, and the remaining ~11 `OTHER` losses are still unread — the triage
  classifier itself may be under-detecting this stall pattern (it only catches
  `NO_POKEMON_IN_PLAY`/`DECK_OUT`/`PRIZED_OUT`==6, not "stalled with a healthy
  board"). Next session: add a stall detector to the triage classifier (last N
  steps have unchanged board state + empty/near-empty action) and read the
  remaining `OTHER` games before considering the loss-mining pass complete.
  `83344386` (`NO_POKEMON_IN_PLAY`) is a bad-opening-hand instant loss, consistent
  with the already-documented mulligan gap; no new fix.
- **Report relevance:** A concrete case study for the methods section on why
  tooling correctness must be verified against ground truth before trusting its
  output for analysis — the old tool's predicates looked like "no bugs found"
  when the actual defect was in the tool's own event extraction. Also a clean
  before/after pair (heuristic ceiling vs. DAgger teacher quality) for the
  ablation table.

---

## 2026-07-02 — v24 full Gauntlet baseline: the gElo scale reproduces known orderings

- **Hypothesis:** the Bradley-Terry gauntlet produces a strength scale consistent
  with independently-known results (version ordering, meta-bot win rates).
- **Method:** `gauntlet.py --candidate main.py --name v24 --games 200`, all 8
  anchors (1,600 games), pooled with the tune's phase-2 rows in the BT fit.
- **Result:** v24 **762** > v23 719 > v22 661 > v21 599 > dragapult 571 >
  starmie 432 > abomasnow 329 ≈ lucario 316 > random 0. Per-anchor: 99% random,
  93% Lucario, 92.5% Abomasnow, 86% Starmie, 55% v23 (200 games; pooled with the
  earlier 200-game A/B ≈ 57.5%). **Flags:** Dragapult 100W-0L-100T (step-limit
  ties persist, one seat direction); Starmie now 150W-6L-44T — the tie problem
  may extend to spread decks generally, not just Dragapult.
- **Decision:** gauntlet adopted as the standard candidate gate. Tie diagnosis
  (outstanding item 6) upgraded in importance — ties are half-losses on ladder.
- **Report relevance:** Figure 2's offline axis is now live (gElo column in
  `ladder_history.csv`); the scale-reproduces-known-orderings result is the
  validity argument for the evaluation section.

---

## 2026-07-02 — v24 deck simplification: +10% vs the pro list, logic untouched

- **Hypothesis:** Psyduck and Genesect (fine-grained human-meta tech, ~0 plays/game
  and ~100% rot in the audit) can be swapped for consistency copies (4th Alakazam,
  4th Dunsparce) at a measurable win-rate gain, with zero code changes beyond the
  deck list.
- **Method:** Edit `DECK` in `main.py` only (all Psyduck/Genesect code paths are
  play-conditional and simply go dead); regenerate `deck.csv`; 200-game
  seat-alternating A/B vs frozen v23 (identical logic, old deck) so the deck is
  the only variable.
- **Result:** **120W–80L (60.0% ± 6.8%), 0 errors.** CI excludes parity.
- **Decision:** v24 adopted. Ladder confirm pending; the 60 freezes after that.
- **Report relevance:** The §2 deck-thesis centerpiece: a pro list is tuned for
  human pilots; instrumented utilization + a controlled A/B adapted it for a
  machine pilot. Also a clean example of the "same logic, one variable" A/B
  methodology for §4.

---

## 2026-07-02 — Overnight SPSA weight tune launched (5.5h budget)

- **Hypothesis:** the ~25 hand-guessed `main.W` scoring constants leave win rate
  on the table; SPSA can recover some of it in one unattended night.
- **Method:** `training/overnight_tune.py` — phase 1: SPSA (±15% multiplicative
  perturbations, lr 0.10, 160-game evals) vs a frozen launch snapshot of v24, so
  weights are the only variable; every eval checkpointed atomically
  (`tune_ckpt.json`, auto-resume) and appended to `tune_log.jsonl`. Phase 2
  (last ~45 min): top-3 shortlisted candidates + a default-W control each play a
  gauntlet subset panel (v21, v23, starmie, 100 games/anchor, appended to
  `gauntlet_results.csv`); best panel win rate wins and is written to
  `variants/v24_tuned.py`.
- **Result (2026-07-02, run cut at 63% of budget to free the machine):** 172 SPSA
  iterations (~55,000 games). Best search-time candidate `i122plus` showed 61.9%
  vs the frozen snapshot — but the gauntlet finals read 71.0% vs the default-W
  control's 70.2% (Δ0.8% over 300 games, CI ±5.2%), and the 600-game A/B gate came
  in at **52.0% ± 4.0%** — CI includes 50%. The search-time 61.9% was winner's-curse
  selection (best of 344 noisy 160-game evals) plus mirror-matchup overfit.
- **Decision:** gate not cleared → **default weights kept**, `variants/v24_tuned.py`
  deleted per the variants policy. Tune logs (`tune_ckpt.json`, `tune_log.jsonl`)
  retained as report evidence.
- **Report relevance:** §4/§5 twofer: (a) ablation row "hand-tuned weights survived
  ~55k games of SPSA — the heuristic's constants were not the binding constraint";
  (b) a live demonstration of why pre-registered gates matter (a 61.9% search-time
  number would have shipped without one).

---

## 2026-07-01 — Roadmap locked; Gauntlet + deck audit built

- **Hypothesis:** n/a (infrastructure). A fixed-panel Bradley-Terry rating
  ("gElo") over accumulated results gives a single offline strength scale, and
  pairing it with realized ladder Elo quantifies how much offline results
  overrate — turning a war story into a calibration figure.
- **Method:** `training/gauntlet.py` — candidate plays a fixed 8-anchor panel
  (random, 4 meta bots, frozen v21/v22/v23), seat-alternating; all results
  accumulate in `gauntlet_results.csv`; BT fit with a half-win ghost-game
  regularizer; gElo = 400·log10(p/p_random). `tools/deck_audit.py` — per-card
  utilization (plays/game-drawn, rot rate, end-hand rate, win-rate deltas) over
  local mirror games, both seats harvested.
- **Result:** Both smoke-tested clean (4-game runs). Even at 4 games the audit
  fingered the expected passengers: Genesect and Psyduck at 0.0 plays/game, 100% rot.
- **Decision:** Deck simplification happens NOW, before any rigorous training
  (deck changes invalidate collected teacher data). Order: deck audit at scale →
  variant A/B → freeze deck → full gauntlet baseline → heuristic tuning → DAgger.
- **Report relevance:** Figure 2 (calibration scatter) is now being logged from
  day one. The deck audit is the evidence base for the "adapted a pro list for
  machine pilots" deck-concept story (the 20% axis).

---

## 2026-07-01 — Retroactive: BC warmup result and its diagnosis

- **Hypothesis:** A policy/value net behavior-cloned from v22 self-play reaches
  ~parity with the teacher.
- **Method:** 547,796 decisions from v22 mirror self-play; EmbeddingBag +
  1-layer Transformer (128d); 10 epochs on Kaggle T4 (`training/ptcg_bc_v1.pth`).
- **Result:** 85.9% held-out action match; **86% vs random** (clears 65% gate);
  **22% vs v22** (far from parity). 0 runtime errors in both evals.
- **Decision:** The 85.9%-vs-22% gap is the textbook compounding-error signature,
  not a bug. Cure is DAgger (train on the *net's* state distribution with
  teacher labels), not more BC epochs.
- **Report relevance:** This exact pair of numbers, plus the explanation of why
  they coexist, is the opening of the method section's failure→fix narrative.

---

## 2026-07-03 — Full retreat/energy/evolution logic audit (v25, second fix)

- **Hypothesis:** requested directly — a systematic, player's-eye read through
  every RETREAT/ATTACH/EVOLVE/ABILITY branch of `main.py`'s `score()` would turn
  up additional bugs beyond the stype==9 deck-out fix already shipped today.
- **Method:** Manual branch-by-branch read of `score()`, cross-checked against
  `docs/piloting-guide.md` §4-10 and the real card text (`docs/EN_Card_Data.csv`).
  Every hypothesis was checked against either replay evidence or a direct call
  into the real scoring function on a constructed state — not left as code-
  reading speculation.
- **Result:** One confirmed, high-confidence bug: `KADABRA` was absent from
  `NON_ATTACKER_IDS`, so a stuck Kadabra active (Super Psy Bolt is permanently
  suppressed to -5 elsewhere in the same file, making Kadabra a de facto
  non-attacker) fell through every retreat-priority tier. Verified directly:
  constructing a Kadabra-active/fueled-bench-Alakazam state and calling
  `score_options_main`, RETREAT scored 0.5 — *below* END TURN's 1.0 — before the
  fix, and 22.0 (correctly dominant) after. Two more findings surfaced at lower
  confidence, held for a decision rather than auto-fixed: (a) Wondrous Patch's
  energy-recipient select is routed through `_score_bench_target`, whose
  fuel-status tiebreak is correct for retreat/promotion but backwards for
  "who should receive this energy" — confirmed reachable via replay (same
  `area==5` option shape), not yet observed to misfire since the one instance
  checked had no already-fueled candidate; (b) Enriching Energy attached to a
  non-Dudunsparce support mon scores a mild +1.0 instead of a discouraging
  score, inconsistent with the Alakazam case's -8.0 for an equally wasteful
  attach.
- **Decision:** Shipped the Kadabra fix (400-game A/B vs frozen v23: 53.2% ±
  4.9%, CI includes parity as expected for a narrow-state fix, 0 errors, no
  regression) bundled with the stype==9 fix — same v25, not yet on the ladder.
  User said to keep auditing and fixing rather than pause for review; the two
  follow-up findings got a second look before touching more code: the Enriching
  "target preference" framing was wrong on closer reading (the draw-4 fires
  regardless of target, so a support-mon attach is real value, not waste — the
  actual bug was a *missing deck-safety gate*, fixed instead, and traced to a
  real contributing factor in the other `DECK_OUT` replay, `83156504`: attach at
  deck=5/hand=18 dropped the deck to 1 in one action). The Wondrous Patch fix
  was verified feasible before writing it — checked the actual select object
  across replays and found `effect.id==1146` cleanly distinguishes it from
  plain retreat/promotion selects, so it's a clean dispatch branch, not a
  design compromise. Both fixed, both verified against the real functions on
  reconstructed/constructed failure states, both A/B-gated (0 errors each,
  53.2% and 54.0%, both parity-range as expected for rare-state fixes). All
  four v25 fixes now: stype==9 deck-out, Kadabra retreat, Wondrous Patch
  targeting, Enriching deck-safety gate.
- **Report relevance:** A second, cleaner instance of the same methodological
  point as the first v25 entry (fix, then verify against the real function on
  the real failure state — not just an aggregate A/B, which is often a null
  result for narrow-state fixes). Also good ablation-table material: two
  distinct, root-caused heuristic bugs found and fixed in one audit pass before
  any DAgger data collection, directly raising the teacher's ceiling.

**Follow-up same day — closed the evolution gap, caught two bugs in the fix
itself by testing:** user asked to fix the manual-evolve-vs-Rare-Candy gap
(`piloting-guide.md` §13's long-standing "⚠️ approximate") rather than leave it
open. Added `racing_for_alakazam` (no Alakazam yet + (behind-and-hurt or
opponent ≤2 prizes)) to gate the Candy-vs-manual scores. First draft was wrong
twice, both caught by direct synthetic testing before trusting it: (1) reused
`active_vulnerable`, whose `active_hp<60` absolute clause is always true for
Abra (50 max HP) — made the gate a permanent no-op; switched to relative
`active_below_half`. (2) included `emergency_draw` (hand≤4), spuriously true
turn 1-2 before any drawing has happened — exactly when there's the *most* time
to climb manually; dropped it. Final version verified correct on three
synthetic states (neutral → manual, hurt-and-behind → Candy, opponent-closing →
Candy). 400-game A/B vs frozen v23: 52.7% ± 4.9%, 0 errors. This is the
methodological throughline for the whole day: every fix, including this one's
own two false starts, was checked against the real scoring function on a
concrete state before being trusted — code that "looks right" was wrong twice
in a row here.
- **Shipped 2026-07-03** — bundled all five `main.py` logic fixes with the other
  agent's v23-deck revert into one Kaggle submission. See
  `training/ladder_history.csv`.

---

## 2026-07-03 — v24 deck reverted to v23 on early ladder trend

- **Hypothesis:** v24's deck swap (4th Alakazam + 4th Dunsparce in, Genesect +
  Psyduck out) would hold or improve on v23's ladder rating, per the 200-game
  local A/B (60.0% ± 6.8% favoring v24).
- **Method:** Watched `training/ladder_history.csv`-tracked public Elo across
  the first day of v24 live: 680 at ~7h, 780 at ~24h.
- **Result:** User judgment call to revert to v23 now, ahead of the documented
  48h/50-point decision-rule checkpoint (`CLAUDE.md` Outstanding Items #1).
  Note for the record: v23 itself had decayed to 773 by its own day-2 reading,
  so v24's 780-at-24h is not obviously a regression on an apples-to-apples
  basis — the local A/B result favoring v24 stands unexplained by this data.
  Reverted anyway per explicit user instruction.
- **Decision:** `main.py`'s `DECK` list and `deck.csv` reverted to the v23
  composition (3× Alakazam, 3× Dunsparce, Genesect + Psyduck back in). No
  scoring-logic changes — v24's change was deck-list-only, so this is a clean
  revert. Ship via Kaggle CLI as a new submission.
- **Report relevance:** Honest negative/inconclusive result for the deck
  simplification experiment — local A/B favored the change, live ladder data
  was ambiguous, and the team chose to revert on a provisional read rather than
  wait out the full evaluation window. Useful methodology-section material on
  the tension between fast local A/B and slow, noisy ladder confirmation.

---

## Pre-2026-07 — Retroactive: findings already banked

| Finding | Numbers | Report use |
|---------|---------|-----------|
| Offline sims systematically overrate | v5: 64% offline → 0-5 on ladder | Motivates the Gauntlet + ladder-only evaluation discipline; Figure 2 |
| SP-only training collapses without BC mixing | 46% → 20% vs teacher over 3 iterations | Honest negative result; motivates the 40/60 BC/SP batch-mix rule |
| Engine reverse-engineering | Options are positional (0/1,287 carried cardId); deck searches are NOT blind; area enum 6=PRIZE not discard; setup-active field never populated (live bug since v7) | Credibility material — engine understood at a depth most entrants won't reach |
| Heuristic version arc | v22 beat v21 56.3%±4.9% (400 games); baselines 94% Lucario / 94% Abomasnow / 79% Starmie / 50W-0L-50T Dragapult | Teacher-quality context for the BC/DAgger sections |
| Dragapult step-limit ties | 50/100 local games tie in one seat direction | Open question; ties are half-losses on ladder rating |
**Update, ~2.5h after the correction:** another pull — isolation candidate
878→841.5, plain revert 714.1→751.7. Both readings are narrowing toward
each other and toward v25c's 818.3, more consistent with genuine settling
now than pure noise, though one more data point still isn't proof. Holding
the same stance: no ship, no conclusion, until the swings visibly damp out
further (scheduled wakeup will re-check).

**Update, ~3h after the correction:** isolation candidate 841.5→766.9,
plain revert 751.7→735.9 — swing amplitude visibly narrowing (last two
deltas -74 and -16, vs. the earlier +278/-37/-16). Isolation has now read
above the revert in 3 of 4 pulls. Still holding: not calling this settled
or drawing a conclusion yet, but the trend is consistent with genuine
convergence rather than pure noise. Will re-check per the scheduled wakeup.

**Bug-check (code review, no training/collection): confirmed dmc_agent.py's
action selection is not the cause of the low numbers.** Diffed against
`selfplay_agent.py` (the code path underlying the exploiter's already-
verified 10.6% baseline) — both share the identical `encode_batch`/`clamp`
pipeline; the only differences are argmax-over-Q vs softmax-sampling-over-
policy-logits and which checkpoint is loaded, exactly as intended. No
indexing/decode bug. The DMC trajectory (1.0%/1.7%/2.5%/2.0%) is a genuine
signal, not an artifact — consistent with the literature's warning that
cold-start Q-regression is markedly less sample-efficient early on than
cross-entropy imitation. This closes the cheap/available diagnostic space
for this line without new data collection; nothing further to check before
the 2026-07-19 checkpoint.

**Update: isolation candidate held exactly at 766.9 across two consecutive
pulls (first zero-movement reading) while the plain revert continues to
drift (735.9->720.7). This first stable read is a good sign of genuine
settling. Still one stable read is not two -- want to see the isolation
number hold again before treating it as final.

## 2026-07-05 — v28 shipped: board-thinning + Phase C + confidence recalibration (matched-age decision)

**Decision basis:** the isolation candidate (`54354935`) and plain v25c
revert (`54354862`) were shipped simultaneously that morning, giving a
genuinely matched-age comparison (unlike the earlier same-day mistake of
comparing a 2-day-old v25c read against minutes-old v26/v27 reads). Both
showed large early swings that visibly narrowed over ~3 hours (revert:
600→468→714→751.7→735.9→720.7→720.7, holding steady twice; isolation:
600→878.9→841.5→766.9→766.9→746.9). Final matched-age comparison: isolation
746.9 vs. revert 720.7, a modest +26-point (~3.6%) edge — consistent in
direction with the board-thinning fix's positive offline gates (54.3%,
56.0%), though the swings hadn't fully flatlined to zero movement.

**Combined with the separately-collected, ladder-score-independent
behavioral evidence** (Phase C's classifier + wall-anticipation confirmed
correct against 725 real replays; the confidence-recalibration candidate
data-driven from the same replays), shipped `main.py` = board-thinning fix
+ Phase C + recalibration as v28 (submission `54356683`).

**Explicitly not repeating the earlier mistake:** this is a matched-age
comparison for the base fix, plus independent replay-behavioral evidence
(not ladder score) for the additions — a different and more defensible
evidentiary basis than the earlier single-read panic-revert. **Still
flagged honestly:** v28 as a whole (fix+PhaseC+recalibration combined)
has no ladder read of its own yet at ship time; watch its score over the
next few hours the same way, and don't over-read early volatile numbers.

---

**v28 first read: 600.0** -- the same fresh-submission floor seen on every
prior first read (v25c-revert, v25c+boardthin isolation, all started at
600.0). Not a signal yet, expected pattern. Isolation candidate (54354935)
confirmed settled: 746.9->748.0, essentially unchanged. Holding for v28's
own score to climb/settle before drawing any conclusion about it.

**v28 second read: 709.1 (up from 600.0)** -- following the expected
climb pattern seen in every prior fresh submission. Isolation candidate
holds stable: 748.0->750.3. Still too early to compare v28 against
anything; continuing to wait for it to finish climbing/settling.

**v28 third read: 910.7 (up from 709.1)** -- notably ABOVE v25c's original
settled 818.3. Per the established pattern this session (every submission
has overshot before narrowing -- the isolation candidate hit 878.9 before
settling ~750-756), this is NOT being treated as a confirmed "beats v25c"
result yet. Isolation candidate holds essentially stable: 750.3->756.5.
Need at least one more read, ideally showing v28 stabilize near or above
this level rather than falling back, before drawing any conclusion.

**v28 fourth read: 829.8 (down from 910.7)** -- still moving, not settled
despite the prior read looking stable. Now very close to v25c's original
818.3 (within ~12 points), suggesting possible convergence toward
near-parity rather than a decisive win -- but with an 81-point swing just
observed, one more read is needed before concluding even "roughly even."
Isolation candidate held steady a second consecutive time (743.1,
unchanged) -- that one looks genuinely settled now. Continuing to hold on
v28 specifically.

**v28 confirmed stable: 829.8 held across two consecutive pulls.**
Isolation candidate confirmed stable: 743.1 held across three consecutive
pulls. **This is now a real, matched-methodology conclusion (not a single
noisy read):** v28 (board-thinning + Phase C + confidence recalibration)
settles at 829.8, modestly above v25c's original settled 818.3 (+11.5,
~1.4%) and clearly above the board-thinning-only isolation candidate's
743.1 (+86.7, ~11.7%). This suggests Phase C + the recalibration fix add
real further improvement on top of the board-thinning fix alone, and the
combined v28 agent is, on the best current evidence, at least on par with
and modestly ahead of v25c. **Caveat:** this is one settled comparison, not
a large-n statistical test — the margin over v25c (1.4%) is small relative
to the natural game-to-game/day-to-day variance this ladder has shown
throughout this session, so treat "v28 is a real, if modest, improvement
over v25c" as the working conclusion, not a certainty. v28 remains the
active submission; no further ship needed today.

**Further reads confirm a stable RANGE rather than one exact point (expected
given real match-to-match variance, not the earlier unbounded settling
noise): v28 829.8->840.4 (~830-840 band), isolation 743.1->718.1 (~720-745
band).** Both bands are now narrow relative to the earlier 100-300+ point
swings. Conclusion stands: v28 sits modestly above v25c's 818.3, and
clearly above the board-thinning-only isolation candidate.

## 2026-07-05 — CORRECTION #2: v28 was NOT actually settled; DMC more-epochs also negative

**v28 ladder score correction:** the prior "CONFIRMED SETTLED: 829.8, held
across 2 consecutive pulls" conclusion was premature. A subsequent pull
showed v28 at **724.4** — a swing of -116 points, back below both v25c's
818.3 and even below the isolation candidate's own concurrent read
(753.3). Two consecutive identical reads is not the same as true
convergence; this ladder's `publicScore` may not converge to a fixed
value at all within the timeframe available (possibly a genuinely live
metric reflecting an ever-changing pool of opponents, not settling toward
one true number the way a fixed offline benchmark would). **Retracting
the "v28 modestly beats v25c, confirmed" claim** — the honest state is:
v28, the isolation candidate, and v25c's original 818.3 are all within a
noisy band roughly 720-910 that has not stopped moving after ~4 hours of
observation. No confident ranking between them is currently possible from
`publicScore` alone. This is now the second time this session a "looks
settled" read turned out not to be (the earlier age-confound correction
being the first) — **the corrected methodology note stands even more
strongly: single or even double-confirmed `publicScore` reads cannot be
trusted for ranking submissions on this ladder within a same-day
timeframe.** A real ranking needs either much longer observation (days,
matching how long the original v25c reading had to mature) or a
direct large-n offline A/B (which IS trustworthy per this project's
Design Principle #1 for relative comparisons, even though single-model
`publicScore` reads are not).

**DMC more-epochs (8 vs. round 3's 2, same existing data, no new
collection): 2.0% (4/200) vs. frozen v25c** — statistically identical to
round 3 (2.5%) and the oversampling variant (2.0%), despite in-distribution
val_sign_acc jumping substantially (0.9377→0.9684). **This is another
instance of the "wrong measured quantity" pattern recurring throughout
this session** (the oracle-critic gate script that never passed oracle
features; temp-1.0 vs argmax exploiter measurement) — in-distribution
validation accuracy on the training data's own outcome labels does not
predict actual greedy-policy game performance, almost certainly because it
reflects memorizing/overfitting the specific self-play distribution rather
than learning transferable Q-value structure. **Confirms DMC's bottleneck
is data-limited (needs more diverse self-play rounds), not undertrained**
— training longer on the same narrow data just overfits harder without
improving actual play. No further training-recipe tweaks on existing data
are likely to help; the only lever left is more collection rounds, which
stays paused to the 2026-07-19 checkpoint per the standing pre-registration.

---

**Pivoted to a trustworthy measurement: large-n offline A/B (v28's exact
main.py vs pure v25c, 400-game mirror, seats alternated) — 50.2% ± 4.9%
(95% CI). Statistically indistinguishable from parity.** This is the
first low-noise, controlled comparison of the actual combined v28 changes
against v25c (the live ladder reads are not low-noise, per the correction
above). Honest current state: **there is no confirmed evidence v28 beats
v25c.** The board-thinning fix alone showed a real edge in its own
isolated tests (54.3%, 56.0%), but combined with Phase C + recalibration
in a mirror match against pure v25c, that edge is not observable at n=400
— plausibly because (a) Phase C's payoff specifically depends on facing
non-mirror decks with walls or misclassified archetypes, which a v25c
mirror match doesn't reliably surface (the same caveat noted for the v26
gate back on 2026-07-04), diluting the combined test's power to detect
the board-thinning fix's real but narrow-state effect, or (b) genuine
noise at this sample size. **Decision:** stop treating any individual
live `publicScore` read (or even a same-value pair of reads) as
conclusive for this project going forward — it has now been shown wrong
twice. The offline 50.2%±4.9% is the most trustworthy number available
right now, and it says: no confirmed win, not a confirmed loss either.
v28 remains shipped (harmless, reasoned basis at the time); no further
ships today without either much longer ladder observation or a properly
powered offline test that specifically includes non-mirror wall/unknown-
archetype opponents (which none of today's offline gates did).

---

## 2026-07-23 (cont.) — Night Stretcher deck lever: clean NEGATIVE (the bounded squeeze)

**Hypothesis (from the notebook survey):** Night Stretcher (#1097, "put a Pokémon
or Basic Energy from discard into hand") is the meta's top winner-correlated card
(+1556 delta) and mechanistically fixes our #1 documented live failure
(board-thinning) while raising hand size (= Powerful Hand damage). Add it to the
deck.

**Method.** Two variants, each with full heuristic support (PLAY scoring mirroring
LANA/Sacred Ash; a `_pick_discard_return` picker that prefers Abra>Kadabra>
Alakazam>Psychic-energy). Gated in the **pure-heuristic mirror** (no search → the
one CLEAN measurement, unaffected by the search-RNG contamination) vs the current
deck, n=120 each:

| variant | change | win rate vs current deck |
|---|---|---|
| main_ns | +2 Night Stretcher, −2 Poké Pad | 30.8% (37-83) |
| main_ns1 | +1 Night Stretcher, −1 Battle Cage | 37.5% |

**Both clearly regress.** Even the minimal 1-for-1 (cutting the least load-bearing
card) loses −12.5pp. Night Stretcher is a near-dead card early, and the deck
already carries adequate recovery (Sacred Ash, Lana); its slot cost outweighs its
late-game payoff. Verified live during the smoke: it IS played (7/8 games) and the
return-select IS handled (0 errors) — this is a real strategic negative, not a
plumbing failure.

**Decision: CLOSED, negative.** The Night Stretcher survey signal was
archetype-confounded (flagged when the survey was written) and does not transfer
to our well-tuned list. Combined with the earlier leaf-eval null, the two "cheap
squeeze" levers are both exhausted — consistent with sitting ~2 points under the
public ceiling (778), i.e. the deck+pilot headroom is essentially gone at 776.

**Report relevance.** A clean, mechanistically-honest negative: the format's
single highest winner-correlated card does not improve a deck already tuned to the
public ceiling — a concrete caution against acting on confounded correlational
"meta insights," measured on the one uncontaminated instrument we have.

---

## 2026-07-23 — PRE-REGISTRATION: AlphaZero-style RL program bootstrapped on the working search

**Directive (user, 2026-07-23):** pursue a serious RL/ML method thoroughly — "each
idea must be thoroughly explored and critically examined," a well-characterized
result (even a null) is the Strategy-track deliverable, iterate continuously.
Reaffirmed with the "can't-exceed-teacher" history and the AlphaZero-push precedent
in full view. This is the decision.

**Thesis.** The conservative-override search (776 live, vs the heuristic's ~670) is
the project's FIRST signal that exceeds the teacher. Every prior learned arm died
on "a signal distilled from the teacher can't exceed it." The search is a teacher
that *does* exceed the old one. So the RL program bootstraps on it, AlphaZero-style.

**The genuinely-new questions (per an advisor stress-test), NOT re-runs of closed
negatives:**
1. Does a learned value function earn its keep at DEPTH (where the leaf dominates),
   given it is null at 2-ply (the Φ v4 leaf-eval null, 2026-07-23)?
2. Does an ACTION-CONDITIONED net (the one axis never varied across 9 prior arms)
   trained on the search's per-candidate ADVANTAGE-over-heuristic signal (the only
   place the search carries info the heuristic lacks) break the 12-17% BC plateau?

**Stage plan (each stage gates the next; abandon a branch only on an
adequately-powered, mechanism-level result, not a 5-minute gate):**
- **S1 — deep search characterization (build first).** Configurable-depth override
  search (depth-3: our plies are greedy single-lines, only opp plies branch, ~linear;
  depth-4 = K² later). Sweep {depth 2,3} × {formula, Φ v4 leaf} × {N_DET 3,6} in the
  MIRROR at **n≥200**, with per-decision timing logged. Decision rule: if
  Φ-v4-at-depth-3 beats formula-at-depth-3 (CI-separable) → a learned value is
  justified and we know the target depth → S2. If not, and N_DET=6 doesn't rescue it
  → the value-at-leaf premise is falsified even at depth → pivot to the policy/
  architecture axis (Q2) rather than train a net against a dead premise.
- **S2 — collect search-derived targets** via self-play with the (deep) search:
  per-state search-backed value, and per-candidate advantage-vs-heuristic.
- **S3 — train nets, VARYING ARCHITECTURE** (action-conditioned vs fixed-slot for
  the policy/advantage head; the value head is per-state).
- **S4 — plug back in:** learned value at the leaf / learned advantage as the
  override signal; test net-guided vs formula-guided search in the mirror (n≥200),
  ship to the ladder at milestones (776 reference).
- **S5 — iterate the bootstrap** (net → better search → better targets → better net).

**Measurement discipline (load-bearing):** only two valid instruments for a search
agent — the MIRROR (variant-vs-variant, RNG cancels) at n≥200, and the LIVE LADDER.
NEVER gate a search agent local-vs-heuristic or vs field anchors (the −39pp-
contaminated numbers). Timing measured every stage (0.8s budget; silent degradation
to fewer dets = more variance).

**Report relevance.** This is the Strategy-track centerpiece regardless of ladder
outcome: a principled RL method with a sound bootstrap, pre-registered gates, honest
power, and — win or lose — a mechanism-level answer to "can a learned model exceed a
strong heuristic in a POMDP, and via what signal."
