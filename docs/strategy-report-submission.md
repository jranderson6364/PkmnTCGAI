# The Evaluator Is the Hard Part

*Kaggle Writeup body. Local scaffolding is at the bottom under "Local notes", which is
not part of the submission.*

---

## Subtitle

*We built a placebo control and an exposure audit for this competition's own leaderboard.
They put its minimum detectable effect at ~150 rating points — larger than every
improvement we attempted, including the one we announced.*

---

## Summary

| | |
|---|---|
| **Deck** | Alakazam single-prize control; `Powerful Hand` = 20 × hand size |
| **Agent** | Phase-keyed option scorer, 1,510 lines, 29 tuned weights |
| **Ladder** | 597.6 over 306 games, rank 3756/6721 |
| **Learned arms** | 8 closed on pre-registered kill rules, 1 inconclusive |
| **Contributions** | A search placebo control; a publicScore power model; a deck-vs-pilot separation |

---

## 1. The problem

Imperfect information where the hidden fact that decides games is specific: **whether the
opponent's Active holds one of the two Special Energies that blank our only attack.**
Options are variable (2–50, positional), reward is win/loss across ~150 decisions, and
timeout is an instant loss. No perfect-information state exists to search, which rules out
vanilla AlphaZero and points to determinization and belief-state methods. And **a strong
hand-authored heuristic is cheap and hard to beat** — so the task is not "learn to play"
but "learn to *exceed* a strong teacher."

---

## 2. The deck, co-designed with its pilot

**Powerful Hand places damage counters**, so it ignores Weakness, Resistance and damage
reduction. The only text that stops it is "prevent all effects of attacks" — **Mist
Energy** and **Rock Fighting Energy**. Nothing else in the format walls us, which is why
Crustle's ex-blocking ability is irrelevant to us, and why our answer to being walled is
energy removal rather than more damage.

Hand size is both resource and damage stat, so the deck runs no Professor's Research and
no Iono — they are damage cuts. It draws in increments: Kadabra +2 and Alakazam +3 on
evolution, Dudunsparce's Run Away Draw for 3.

**Key cards.**

- **Telepath Psychic ×4** (vs Basic Psychic ×2) — pays the attack cost *and* benches 2 Abra
  on attach: energy and development in one card.
- **Enriching Energy ×1 → Dudunsparce only.** Colorless, so it *cannot* pay Powerful Hand's
  cost and never goes on Alakazam. Run Away Draw shuffles Dudunsparce and the Enriching
  back, re-attaching and re-drawing the same ACE SPEC all game.
- **Enhanced Hammer ×2** — the *only* real answer to a wall: strip the Special Energy.
- **Rare Candy ×3** (skip Kadabra when racing); **Sacred Ash ×1** (recover the line from
  discard); **Fezandipiti ex ×1** — a deliberate 2-prize liability in an otherwise
  single-prize list, accepted for Flip the Script (draw 3 after a KO).

**The trade, measured.** Prize-trade efficiency **2.35** — prizes taken per prize
conceded — bought with the pool's slowest setup (first attack turn **6.0** vs 2.4–4.5).
The simplification pays for itself in consistency: a **22.2% mulligan rate off 11 Basics,
lowest of the five bake-off decks** (next best 25.9%, worst 60.1%). Only **~9% of games**
carry a wall, and it sits *outside* the five common archetypes (0–3%).

**A deck decision we got wrong, measured.** Night Stretcher, the format's *top*
winner-correlated card, should fix our worst failure mode — board-thinning, where 10 of 27
sampled losses end with no Alakazam-line Pokémon in play. Tested in two configurations it
was **sharply negative: 30.8% and 37.5%.** Winner-card correlation is archetype-confounded
and does not transfer to a deck whose damage scales with hand size. (Genesect ×1 is also
dead weight: **0.0 plays per game.**)

**The finding that came out of freezing the deck.** A pre-registered bake-off, five decks,
full round-robin, 200 games per pairing:

| tier | pilot | result |
|---|---|---|
| 1 | each deck's own pilot | Alakazam BT-Elo **1010** vs 577 next best; ≥93% vs every challenger |
| 2 | one fixed deck-agnostic greedy pilot | **all ten pairings 50/50**, BT spread **24**, deck-out 22% → **80%** |

Below a pilot-competence floor, deck identity never expresses — matches collapse into
deck-out races. **Deck strength is not a property of the deck; it is a property of the
deck–pilot pair.** Hence the co-design, and the first sign our instruments measured
something other than what we assumed.

---

## 3. The agent we ship

A 1,510-line hand-authored policy — the only thing here that survived contact with the
ladder. It scores every legal option and takes the argmax, so it degrades gracefully when a
situation is unmodelled. Scoring is **phase-keyed** (a bench-fill correct on turn 2 is
wasted tempo on turn 12) over **29 hand-set weights**; a CEM search over 61,440 games
failed to beat those weights, so we kept them — a failed search, not proof of optimality.

- **Threshold-then-stop draw discipline.** The agent draws to exactly
  `ceil(opponent HP / 20)` cards, then *suppresses further draw* — the most
  counter-intuitive rule in the deck, and one a generic pilot never finds. The losses we
  mined were self-inflicted deck-outs holding 16–23 cards.
- **An embedded archetype classifier** gates a bench-tech play: 92.3% held-out against
  five scripted bots, but honestly **82.4% agreement and a 78.7% recognition ceiling**
  against 725 real replays — and the wall *response* is reactive, firing once the
  opponent's energy is visible, not anticipatory.
- **Override modes mined from real losses:** `desperation` (race rather than survive once
  the opponent is 1–2 prizes out), `rescue_mode` (develop before a non-lethal attack in
  the thinning regime — 19–23% recovery versus 7.9%), a bench-target priority that stopped
  it retreating a fueled Alakazam for an empty Psyduck, and `_safe_return`, which returns
  a legal option on any exception.

**One disclosure.** A late edit (`opp_tank_unreachable`) **failed its own pre-registered
kill rule** — 33.9% against a 42.5% baseline — and the revert was never executed before
the ladder closed. It is inside the shipped agent and inside every number in §4 and §6.

---

## 4. The teacher wall

Each arm had a pre-registered hypothesis, threshold and kill rule written before the run,
n=100–400, seats alternated, against a frozen baseline. `[FIG-graveyard]` plots the six
arms measurable on one metric. Three more were judged on value-signal quality and also
failed: an oracle critic at 62.5% sign-accuracy against a 65% bar, AlphaZero-style
self-play at 0.566 versus a 0.584 pre-training baseline, and IQL — which we count as
**inconclusive**, since its 0.477 came from a corpus we later found defective and round 2
never ran. Deep Monte-Carlo is the cautionary one: 2.5% → 8.25% across four levers, then
back to **3.0% at 1.65× the data.**

**Result 1 — fidelity and win rate are flat across the band we reached.** From 74.9% to
83.0% teacher agreement, win rate did not improve (12–17%) — a flat band, not a trend,
since those come from two teachers at n=100 and n=400. The failure is a few game-deciding
decisions that aggregate fidelity cannot see. An independent competitor (public LB 1091)
reports 25% for BC+PPO against their own heuristic on a different deck: the wall is
structural, not our bug.

**Result 2 — a student could not reproduce a teacher edge we could not establish.** We
distilled the *search* rather than the heuristic. Its control read +9.5pp; after
subtracting the sham-placebo floor (§5.1) that is **+6.3 ± 8.4pp, which spans zero** — so
we cannot claim the search was better, and ACAN reproduced none of it regardless. The
diagnostics that predicted this do not depend on the effect's size: confidence was
uncorrelated with correctness, and exact-match precision *fell* (0.119 → 0.054) as data
grew. Mechanism: the search conditions on belief-determinized rollout information the
student's features do not carry. Not can't-exceed-teacher — **can't-reproduce-teacher.**

---

## 5. Three instruments for a leaderboard that misleads

Throughout: **pp** = percentage points of win rate; **points** = ladder rating.

**5.1 A placebo control for search agents.** A *sham search* calls the search API every
turn and **discards the result**, returning the heuristic's move — behaviourally identical
to baseline by construction. In a mirror it read a benign 53.2% (n=400). Against
asymmetric opponents the same do-nothing arm moved matchups toward 50% *in both
directions*:

| opponent | heuristic | sham search | Δ |
|---|---|---|---|
| dragapult | 99% | 60.0% | **−39pp** |
| grimmsnarl | 31% | 40.0% | **+9pp** |
| abomasnow | 90% | 81.7% | −8pp |

Helping what we lose and hurting what we win is the signature of injected noise: the
search *calls* perturb the engine's shared RNG. **Scoping this cuts against us.**
Mirror-measured results are unaffected (the perturbation is symmetric) and a pull toward
50% cannot manufacture a 0-of-50 sweep, so those closures stand. But every *asymmetric*
threshold gate we ran on a search agent is contaminated — including **the gauntlet gate on
which we reverted our own endgame search** (73%/75% against an 88% bar). We cannot say
whether that agent was good or bad: we retired it on a reading the instrument was not
entitled to make. One honest gap: we logged the mirror arm's n=400 but **never recorded the
per-opponent arm sizes**, so we can quote the swing and not a confidence interval on it.
`[FIG-placebo]`

**5.2 An exposure audit, and a power model.** We uploaded the same agent code five times
(two verified byte-identical, SHA-256 `acef3750…`):

| games | 37 | 45 | 173 | 202 | 306 |
|---|---|---|---|---|---|
| score | 555.9 | 708.9 | 621.1 | 673.5 | 597.6 |

We first read the spread as an 88-point noise *floor* — a bar to clear. Wrong: ratings seed
at a 600 floor and random-walk toward truth as games accumulate, making it a **convergence
curve**. The two lowest-exposure copies are the two extremes. `[FIG-exposure]`

**Which σ applies, stated explicitly, because the two estimates disagree — and that
disagreement *is* the finding.** From the three ≥173-game ships, σ̂ = **39** (df 2), so
SE = 55 on a difference and a **minimum detectable effect of ~154 points at 80% power.**
From the two <50-game ships, σ̂ = **108** (df 1), so SE = 153.

**5.3 What that did to our best result.** We shipped a 2-ply conservative-override search
~15 seconds before a byte-identical control and announced **+194.8 points** as the
project's first real ladder win. We never asked how many games it rested on. Both sides
had played ~40.

| pair | games/side | search | control | Δ | vs its regime's σ |
|---|---|---|---|---|---|
| placeholder | ~40 | 750.7 | 555.9 | **+194.8** | 1.3 SE, p ≈ 0.20 |
| belief | ~310 | 571.8 | 597.6 | **−25.8** | 0.5 SE, p ≈ 0.64 |

Both are consistent with zero. **The load-bearing dependency, stated plainly: judged
against the high-exposure σ, +194.8 would read 3.5 SE and survive.** Our retraction rests
on low-exposure reads being genuinely noisier — supported by the mechanism and by the
pattern across all five ships, but directly by two points. It is an exposure-mismatch
argument, not a power argument, and we would rather say so than let a table cell imply
otherwise. We had a pre-registered rule for this comparison; it **fired, and it was
wrong** — it compared a frozen 43-game number to a converged 311-game one.

**5.4 Offline strength barely predicts ladder score.** We assembled four public agents of
*known* ladder score (739.7–933.8), every scripted anchor we owned having read ≤6% against
our champion. A single-reference fit looked usable (**R² = 0.537**); the full round-robin
collapsed it to **R² = 0.004**, slope slightly negative. The panel ranks by matchup
composition, not skill — 3-of-5 Alakazam, and the highest-rated agent places 4th of 5
offline. The 2-ply search is the case in point: **+22pp in an offline mirror, nothing
detectable on the ladder.** `[FIG-calibration]`

None of §5.2 is Pokémon-specific: any leaderboard seeding entries at a floor and updating on
accumulated matches behaves this way.

---

## 6. Our own agent's consistency

| probe | result |
|---|---|
| Same agent, two independent gauntlet runs | gElo **575 → 568** (Δ7, scale where random = 5) |
| Going first vs second, n=400 | 104–96 as P1, 99–101 as P2 — no seat asymmetry |
| Per-anchor, 200 games each | 96–98.5% on four scripted bots; **63–68.5%** against our own older versions |

**We will not lean on the 96–98.5%:** those are opponents we crush, while every public
agent in our calibrated panel beats us. The honest test is the one discriminating opponent
we built — a scripted Grimmsnarl counter-bot, which **beats our champion 57.5%** — and real
Grimmsnarl decks, which beat us **74–75% across 77 mined games.** Shadow Bullet hits our
uniformly Dark-weak line and 320 HP outscales Powerful Hand: a single-attacker line with
one Weakness is *structurally* exposed, and no piloting fixes it.

---

## 7. Final agent, and the comparison we owe the reader

**Our final agent is the hand-authored heuristic at 597.6 over 306 ladder games**, rank
3756 of 6721. It holds the final slot because it is the most-exposed submission and
re-shipping would reset exposure to ~85 games, below the point where the number means
anything. Candidly, that ordering was an **accident**: the backstop shipped 15 seconds
after the experiment, per a safety convention, not a decision.

**And the comparison that matters most.** Two public, forkable notebooks pilot *our own
deck* at **778.2 and 739.7** — roughly 180 points above us, or 1.2× our own MDE. So unlike
every improvement we attempted, **it is an effect our instrument can resolve** (we did not
audit their exposure, so treat it as indicative). The honest reading is not that the
leaderboard defeated us: **the pilot was the gap**, and it is the one ladder-scale effect
we could measure.

Noise was binding at the scale of the improvements we could engineer (~25 points), never at
the scale of the gap to better pilots (~180) or to the top-8 cutoff (~550). Those gaps are
real and we did not close them. What we hand the next competitor is the pair of instruments
that would have said so in week one instead of week sixteen.

---

## Local notes (not submitted)

**Last updated:** 2026-08-11 (revision 4 — fact-check audit: removed a false ACE-SPEC
mechanic claim, corrected Night Stretcher from "untested" to tested-and-negative,
reclassified IQL as inconclusive (9 arms → 8+1), W 32→29 tuned, real per-anchor spread,
placebo n=60, corrected the endgame-withdrawal reason, downgraded the classifier to its
real-replay figures)
**Deadline:** Sep 13, 2026, 7:59 PM EDT · **Cap:** 2,000 words (penalty over)
**Hard constraint:** no Pokémon card art in any figure (disqualification risk)
Length: `python tools/wordcount.py`. Full argument: `docs/strategy-report.md`.

| attachment | contents |
|---|---|
| Public notebook | `notebooks/ptcg-evaluation-instruments.ipynb` — reproduces the power model, the placebo control and the R²=0.004 calibration from inlined data, standalone |
| GitHub repo | `docs/report-log.md` — every experiment dated, with pre-registrations and retractions |
| Media gallery | FIG-graveyard, FIG-placebo, FIG-exposure, FIG-calibration (all built by `tools/make_report_figures.py`) |

---
