# The Evaluator Is the Hard Part

*Kaggle Writeup body. Local scaffolding is at the bottom under "Local notes", which is
not part of the submission.*

---

## Subtitle

*We built a placebo control and an exposure audit for this competition's own leaderboard.
They put its minimum detectable effect at ~170 rating points—larger than every
improvement we attempted, including the one we announced.*

---

## 1. The problem

Imperfect information where the hidden fact that decides games is specific: **whether the
opponent's Active holds one of the two Special Energies that blank our only attack.** No
perfect-information state exists to search, which rules out vanilla AlphaZero and points to
determinization and belief-state methods. And **a strong hand-authored heuristic is cheap
and hard to beat**—so the task is not "learn to play" but "learn to *exceed* a strong
teacher."

---

## 2. The deck, co-designed with its pilot

**Powerful Hand places damage counters**, so it ignores Weakness, Resistance and damage
reduction. The only text that stops it is "prevent all effects of attacks"—**Mist
Energy** and **Rock Fighting Energy**. Nothing else in the format walls us, so our answer
to a wall is energy removal, not more damage.

Hand size is both resource and damage stat, so no Professor's Research and no Iono—they
are damage cuts. Draw comes in increments: Kadabra +2, Alakazam +3 on evolution,
Dudunsparce's Run Away Draw for 3.

**Key cards.**

- **Telepath Psychic ×4** (vs Basic Psychic ×2)—pays the attack cost *and* benches 2 Abra
  on attach: energy and development in one card.
- **Enriching Energy ×1 → Dudunsparce only.** Colorless, so it *cannot* pay Powerful Hand's
  cost. Run Away Draw shuffles both back, re-attaching and re-drawing the same ACE SPEC all
  game.
- **Enhanced Hammer ×2**—the *only* real answer to a wall: strip the Special Energy.
- **Rare Candy ×3** (skip Kadabra when racing); **Sacred Ash ×1** (recover the line);
  **Fezandipiti ex ×1**—a deliberate 2-prize liability in a single-prize list, accepted
  for Flip the Script (draw 3 after a KO).

**The trade, measured.** Prize-trade efficiency **2.35** (prizes taken per prize conceded),
bought with the pool's slowest setup (first attack turn **6.0** vs 2.4–4.5) and repaid in
consistency: the **lowest mulligan rate of the five bake-off decks, 22.2% off 11 Basics.**
Only **~9% of games** carry a wall at all.

**A deck decision we got wrong, measured.** Night Stretcher, the format's *top*
winner-correlated card, should fix our worst failure mode—board-thinning, where 10 of 27
sampled losses end with no Alakazam-line Pokémon in play. Tested in two configurations it
was **sharply negative: 30.8% and 37.5%.** Winner-card correlation is archetype-confounded
and does not transfer to a deck whose damage scales with hand size.

**The finding that came out of freezing the deck.** A pre-registered bake-off, five decks,
full round-robin, 200 games per pairing:

| tier | pilot | result |
|---|---|---|
| 1 | each deck's own pilot | Alakazam BT-Elo **1010** vs 577 next best; ≥93% vs every challenger |
| 2 | one fixed deck-agnostic greedy pilot | **all ten pairings 50/50**, BT spread **24**, deck-out 22% → **80%** |

Below a pilot-competence floor deck identity never expresses—matches collapse into
deck-out races. **Deck strength is not a property of the deck but of the deck–pilot pair.**
Hence the co-design, and the first sign our instruments measured something we did not
intend.

---

## 3. The agent we ship

A 1,460-line hand-authored policy—the only thing here that survived contact with the
ladder. It scores every legal option and takes the argmax, so it degrades gracefully when a
situation is unmodelled. Scoring is **phase-keyed** (a bench-fill correct on turn 2 is
wasted tempo on turn 12) over **29 hand-set weights**; a CEM search over 61,440 games
failed to beat those weights, so we kept them—a failed search, not proof of optimality.

- **Threshold-then-stop draw discipline.** The agent draws to exactly
  `ceil(opponent HP / 20)` cards, then *suppresses further draw*—the most
  counter-intuitive rule in the deck, and one a generic pilot never finds. The losses we
  mined were self-inflicted deck-outs holding 16–23 cards.
- **An embedded archetype classifier** gates a bench-tech play: 92.3% held-out against
  five scripted bots, but honestly **82.4% agreement and a 78.7% recognition ceiling**
  against 725 real replays—and the wall *response* is reactive, firing once the
  opponent's energy is visible.
- **Override modes mined from real losses:** `desperation` (race rather than survive once
  the opponent is 1–2 prizes out), a bench-target priority that stopped it retreating a
  fueled Alakazam for an empty support Pokémon, a threat gate against feeding unevolved
  line pieces to an armed attacker, and `_safe_return`, a guaranteed legal fallback on any
  exception.

**One disclosure, and what we did at the deadline.** Two later edits (`rescue_mode`,
`opp_tank_unreachable`) live in our working tree; the second **failed its own pre-registered
kill rule**—33.9% against 42.5%—and was never reverted, so §4/§6 numbers measured after
it carry it. **Our closing submission does not:** with the ladder unable to separate any
candidate (§5.2), we shipped the older gate-clean bytes. Gate status beat recency, and the
agent described here is the agent that ran.

---

## 4. The teacher wall

**Eight arms closed, one inconclusive.** Each had a pre-registered hypothesis, threshold and
kill rule written before the run, n=100–400, seats alternated. `[FIG-graveyard]` plots the
six measurable on one metric. Three more were judged on value-signal quality and also failed: an
oracle critic at 62.5% sign-accuracy against a 65% bar, AlphaZero-style self-play at 0.566
versus a 0.584 pre-training baseline, and IQL, counted **inconclusive**: its 0.477 came
from a corpus later found defective, and round 2 never ran. Deep
Monte-Carlo is the cautionary one: 2.5% → 8.25% across four levers, then back to **3.0% at
1.65× the data.**

**Result 1—fidelity and win rate are flat across the band we reached.** From 74.9% to
83.0% teacher agreement, win rate did not improve (12–17%)—a flat band, not a trend,
since those come from two teachers at n=100 and n=400. The failure is a few game-deciding
decisions that aggregate fidelity cannot see. An independent competitor (public LB 1091)
reports 25% for BC+PPO on a different deck: the wall is structural, not our bug.

**Result 2—a student could not reproduce a teacher edge we could not establish.** We
distilled the *search* rather than the heuristic. Its control read +9.5pp; after
subtracting the sham-placebo floor (§5.1) that is **+6.3 ± 8.4pp, which spans zero**—so
we cannot claim the search was better, and ACAN reproduced none of it regardless. The
diagnostics that predicted this are independent of the effect's size: confidence was
uncorrelated with correctness, and exact-match precision *fell* (0.119 → 0.054) as data
grew. Mechanism: the search conditions on belief-determinized rollout information the
student's features do not carry—not can't-exceed-teacher but **can't-reproduce-teacher.**

---

## 5. Three instruments for a leaderboard that misleads

Throughout: **pp** = percentage points of win rate; **points** = ladder rating.

**5.1 A placebo control for search agents.** A *sham search* calls the search API every
turn and **discards the result**, returning the heuristic's move—behaviourally identical
to baseline by construction. In a mirror it read a benign 53.2% (n=400). Against asymmetric
opponents the same do-nothing arm moved every matchup toward 50%:

| opponent | heuristic | sham search | Δ |
|---|---|---|---|
| dragapult | 99% | 60.0% | **−39pp** |
| grimmsnarl | 31% | 40.0% | **+9pp** |
| abomasnow | 90% | 81.7% | −8pp |

Helping what we lose and hurting what we win is the signature of injected noise: the
search *calls* perturb the engine's shared RNG. **Scoping this cuts against us.**
Mirror-measured results are unaffected (the perturbation is symmetric) and a pull toward
50% cannot manufacture a 0-of-50 sweep, so those closures stand. But every *asymmetric*
threshold gate we ran on a search agent is contaminated—including **the gauntlet gate on
which we reverted our own endgame search** (73%/75% against an 88% bar). We cannot say
whether that agent was good or bad: we retired it on a reading the instrument was not
entitled to make. We **never recorded per-opponent arm sizes**, so we quote the swing
without a CI. `[FIG-placebo]`

**5.2 An exposure audit, and a power model.** We uploaded the same agent code five times
(two verified byte-identical, SHA-256 `acef3750…`):

| games | 34 | 42 | 170 | 199 | 370 |
|---|---|---|---|---|---|
| score | 555.9 | 708.9 | 621.1 | 673.5 | 588.5 |

We first read the spread as an 88-point noise *floor*—a bar to clear. Wrong: ratings seed
at a 600 floor and random-walk toward truth as games accumulate, making it a **convergence
curve**. At the close we re-uploaded that identical tarball and watched it live: **770.0
after 2 games, 651.8 after 42**, beside 588.5 for the copy at 370—same bytes, same day, a
180-point spread. `[FIG-exposure]`

**Which σ applies, stated explicitly—the two estimates disagree, and that disagreement
*is* the finding.** From the three ≥170-game ships, σ̂ = **43** (df 2), giving SE = 61 and a
**minimum detectable effect of ~170 points at 80% power.** From the two <50-game ships,
σ̂ = **108** (df 1), giving SE = 153.

**5.3 What that did to our best result.** We shipped a 2-ply conservative-override search
~15 seconds before a byte-identical control and announced **+194.8 points** as our first
real ladder win, never asking how many games it rested on. Both sides had played ~40.

| pair | games/side | search | control | Δ | vs its regime's σ |
|---|---|---|---|---|---|
| placeholder | ~37 | 750.7 | 555.9 | **+194.8** | 1.3 SE, p ≈ 0.20 |
| belief | ~360 | 580.3 | 588.5 | **−8.2** | 0.1 SE, p ≈ 0.89 |

Both are consistent with zero. **The load-bearing dependency: judged against the
high-exposure σ, +194.8 would read 3.2 SE and survive.** Our retraction rests on
low-exposure reads being genuinely noisier—supported by the mechanism and all five ships,
but directly by two points. That is an exposure-mismatch argument, not a power argument.

**5.4 Offline strength barely predicts ladder score.** We assembled four public agents of
*known* ladder score (739.7–933.8), our scripted anchors all reading ≤6% against our
champion. A single-reference fit looked usable (**R² = 0.537**); the full round-robin
collapsed it to **R² = 0.004**, slope slightly negative—the panel ranks by matchup
composition, not skill. The 2-ply search is the case in point: **+22pp in an offline mirror,
nothing detectable on the ladder.** `[FIG-calibration]`

None of §5.2 is Pokémon-specific: any leaderboard seeding at a floor and updating on
accumulated matches behaves this way.

---

## 6. Our own agent's consistency

| probe | result |
|---|---|
| Same agent, two independent gauntlet runs | gElo **575 → 568** (Δ7; random = 5) |
| Going first vs second, n=400 | 104–96 as P1, 99–101 as P2—no asymmetry |
| Per-anchor, 200 games each | 96–98.5% on four scripted bots; **63–68.5%** vs our older versions |

**We will not lean on the 96–98.5%:** those are opponents we crush, while every public
agent in our calibrated panel beats us. The honest test is the one discriminating opponent
we built—a scripted Grimmsnarl counter-bot, which **beats our champion 57.5%**—and real
Grimmsnarl decks, which beat us **74–75% across 77 mined games.** Shadow Bullet hits our
uniformly Dark-weak line and 320 HP outscales Powerful Hand: a single-attacker line with
one Weakness is *structurally* exposed, and no piloting fixes it.

---

## 7. Final agent, and the comparison we owe the reader

**Our final agent is the hand-authored heuristic, converged at 588.5 over 370 ladder
games**—our most-exposed read and the only figure we defend. Our closing standing is
higher, on a fresh copy of the same bytes at a fraction of the exposure; by §5.2 that is
not a measurement, so we decline to claim it. Applying the rule when it costs us is the
point.

**The comparison that matters most.** Two public, forkable notebooks pilot *our own deck*
at **778.2 and 739.7**—~180 points above us, 1.2× our MDE, so unlike every improvement we
attempted **it is an effect our instrument can resolve** (their exposure unaudited; treat as
indicative). **The pilot was the gap**—the one ladder-scale effect we could measure.

Noise was binding at the scale of improvements we could engineer (~25 points), never at the
gaps to better pilots (~180) or the top-8 cutoff (~550). Those gaps are real and we did not
close them. What we hand the next competitor is the instruments that would have said so in
week one.

---

## Local notes (not submitted)

**Last updated:** 2026-08-15 (revision 6—final ladder numbers folded in: champion
**588.5 over 370 games** (refreshed 2026-08-16 from 590.2 @ 357 — Δ1.7, 0.04 σ̂ — so the
report cites its own highest-exposure read, as §5.2 demands); σ̂ 43 / SE 61 / MDE ≈170;
the belief-search pair re-read at −8.2 (0.1 SE) at ~360 games/side; exposure counts corrected
by −3; §7 records the closing one-copy re-ship. **1,997 words on the STRICT reading**,
3 words of slack—re-run `tools/wordcount.py` after any edit. Revision 5 notes follow.)

**Revision 5** (2026-08-11)—cut to the cap on the STRICT reading:
**1,999 words counting table text**, verified by `tools/wordcount.py`, which now fails
(exit 1) on overage so this cannot silently regress. Slack is 1 word—re-run the tool
after any edit. Cuts came from duplication, not substance: the Summary table went (every
fact of it is in the body; the arm count was restored to §4), §1 lost the option-space
detail, and §5/§7 lost restatements. Everything load-bearing was kept—the two-σ
disclosure, the public-agent concession, §6's rubric coverage, and the key-card list.)
Revision 4 was the fact-check audit: removed a false ACE-SPEC mechanic claim, corrected
Night Stretcher from "untested" to tested-and-negative, reclassified IQL as inconclusive
(9 arms → 8+1), W 32→29 tuned, real per-anchor spread, corrected the endgame-withdrawal
reason, downgraded the classifier to its real-replay figures, and dropped an inferred
placebo sample size that was never actually recorded.
**Deadline:** Sep 13, 2026, 7:59 PM EDT · **Cap:** 2,000 words (penalty over)
**Hard constraint:** no Pokémon card art in any figure (disqualification risk)
Length: `python tools/wordcount.py`. Full argument: `docs/strategy-report.md`.

| attachment | contents |
|---|---|
| Public notebook | `notebooks/ptcg-evaluation-instruments.ipynb`—reproduces the power model, the placebo control and the R²=0.004 calibration from inlined data, standalone |
| GitHub repo | `docs/report-log.md`—every experiment dated, with pre-registrations and retractions |
| Media gallery | FIG-graveyard, FIG-placebo, FIG-exposure, FIG-calibration (all built by `tools/make_report_figures.py`) |

---
