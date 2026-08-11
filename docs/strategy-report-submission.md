# Strategy Report — SUBMISSION DRAFT (2,000-word cap)

*The Kaggle Writeup body, compressed from `docs/strategy-report.md` (the working
source, which keeps the full argument). Prose carries the argument; tables and
figures carry the evidence; depth is pushed to the attached notebook. Word budget is
tracked per section — check with `tools/wordcount.py` before submitting.*

**Last updated:** 2026-08-11
**Deadline:** Sep 13, 2026, 7:59 PM EDT · **Cap:** 2,000 words (penalty over)
**Format:** Kaggle Writeup (title + subtitle + body) + Media Gallery + attachments
**Hard constraint:** no Pokémon card art in any figure (stated disqualification risk)

---

## Title

**The Evaluator Is the Hard Part**

## Subtitle

*Nine pre-registered learned-agent trials, four measurement pathologies, and how we
caught a +195-point "breakthrough" that was 43 games of noise.*

---

## Opening [~150 words]

The organizers note that "rule-based programming alone may not ensure a high
ranking." We agreed, and spent four months building learned agents to replace our
heuristic pilot. Nine methods, each with a pre-registered hypothesis and kill rule,
each closed negative.

That is not the finding. The finding is **why** we could not tell. Partway through we
shipped a forward search that appeared to beat our heuristic by **+195 rating points**
against a byte-identical control — our best result, and the one this report was
originally built around. It does not exist. The number was computed from 43 ladder
games. Measured at 311 games, the same architecture reads **−25.8** against the same
control.

We report four distinct, quantified ways this competition's evaluation misleads —
offline *and* on the live leaderboard — and the discipline that caught the last one
before publication rather than after. On this problem, **the binding constraint is the
measurement, not the algorithm.**

---

## 1. The problem, and why the obvious methods do not apply [~130 words]

Two-player, imperfect-information: ~40% of state is hidden (opponent hand, both
decks, prizes), the action space is variable (2–50 legal options per decision, with
positional semantics), a turn is a *sequence* of sub-decisions, and reward is sparse
(win/loss only, ~150 decisions per game). Formally a POMDP, which rules out vanilla
AlphaZero — there is no single perfect-information state to search — and points to
determinization and belief-state methods instead.

One property dominates method choice and is easy to miss: **a strong hand-authored
heuristic is cheap to write and hard to beat.** That converts the task from "learn to
play" into "learn to *exceed* a strong teacher," which is a differently-shaped and
materially harder problem. Every method below failed at that specific step, and the
sharpest failure could not even *reproduce* the teacher.

---

## 2. The deck as an argument [~340 words · 20% axis]

**Alakazam single-prize control.** The win condition is *Powerful Hand*:
`damage = 20 × cards in hand`. Hand size is simultaneously our resource and our
damage stat, which makes card economy the central strategic tension and rules out the
format's usual draw-hard staples — Professor's Research and Iono are damage cuts, not
tempo gains. The line is Abra → Kadabra → Alakazam, each evolution drawing cards,
with exactly one Psychic attachment needed on the attacker.

**Why single-prize, non-ex, against an ex-dominated meta.** We concede one prize per
knockout instead of two or three, so the opponent needs six KOs where we need three or
four — an asymmetry that compounds across a long game. It also sidesteps the format's
best wall: Crustle's ability blocks damage from ex attackers, and Alakazam, being
non-ex, hits it normally. Our measured counter-exposure is narrow and specific: Mist
Energy and Rock Fighting Energy negate attack effects on the Active. A 679-replay tech
survey put those cards at 35.8% of Crustle decks and 29.0% of the unrecognized tail
but 0–3% of the five common archetypes, so we anticipate walls from a *belief* read of
the opponent's archetype rather than reacting after the fact.

**The deck was frozen by a pre-registered bake-off, and the result is itself a
finding.** Five decks, full round-robin, 200 games per pairing, seats alternated:

| tier | pilot | Alakazam BT-Elo | next best | spread | DECK_OUT rate |
|---|---|---|---|---|---|
| 1 | each deck's own pilot | **1010** | 577 | 1,010 | 22% |
| 2 | one fixed deck-agnostic greedy pilot | — | — | **24** | **80%** |

As-piloted, Alakazam beats every challenger ≥93% (best challenger: 7.0%). Under a
fixed generic pilot, **all ten pairings are statistically 50/50** and 80% of games end
in deck-out rather than prizes. Below a pilot-competence floor, deck identity never
expresses at all. **Deck strength is not a property of the deck; it is a property of
the deck-and-pilot pair** — which is why we co-designed them, and the first hint that
our evaluation instruments were measuring something other than what we assumed.
`[FIG-deck]` decklist as text + both bake-off tiers.

---

## 3. Nine methods, one structural failure [~380 words]

Every arm used the same protocol: pre-registered hypothesis, threshold, and kill
rule, written down *before* the run; n≥400 games with seats alternated; a frozen
baseline. We report the mechanism, not just the number.

| method | best result | why it failed |
|---|---|---|
| Behaviour cloning | 74.9% teacher agreement, 17% win | compounding error off-distribution |
| DAgger (2 rounds) | 81.9% agreement, 16% win | fidelity rose, win rate flat |
| Sequence transformer | **83.0%** agreement, 12.2% win | independent architecture, same decoupling |
| Advantage-weighted SP | 15.8% vs teacher | value head saturates at ±1; no usable advantage |
| Deep Monte-Carlo | 2.5% → 8.25% | four additive levers, no inflection; **negative** at 1.65× data |
| IQL / oracle critic | 62.5% sign-acc (bar 65%) | privileged signal does not survive dropout to deployment |
| AlphaZero-style self-play | 0.566 vs 0.584 pre-training | more self-play data alone does not clear the baseline |
| Φ v4 value function | best state eval we built (0.650) | transferred **zero** improvement through search |
| ACAN (action-conditioned) | 48.5% vs a 59.5% positive control | see below |

Two results carry the section. First, **fidelity and win rate decouple above roughly
70% agreement** — two independent architectures show it, so the 12–17% ceiling is not
a per-decision-accuracy problem. An independent competitor (public LB 1091) reports
25% for BC+PPO against their own heuristic on a different deck: the wall is structural,
not our bug.

Second, and sharpest: we distilled the *search* rather than the heuristic, with a
positive control proving the search really was +9.5pp stronger. The student captured
**none** of it. Diagnosis: the search conditions on belief-determinized rollout
information that the student's features do not carry. The thesis is therefore stronger
than can't-*exceed*-teacher — in this regime a student **cannot reproduce** a teacher
whose advantage lives in information the student cannot see. `[FIG-graveyard]` the
nine-method table; `[FIG-decouple]` fidelity vs win rate.

---

## 4. Four ways this competition's evaluation lies [~620 words]

This is the report's technical core, and it speaks directly to two Model-Score
criteria — *consistency under repeated matches* and *avoiding over-reliance on
specific matchups or situational advantages*. Each pathology below had already caused
us a wrong conclusion before we isolated it.

**4.1 The live rating has no fixed noise floor — it has a convergence curve.** We
uploaded one byte-identical 24,857-byte tarball (SHA-256 `acef3750…`) five times. It
scored 555.9, 708.9, 621.1, 673.5 and 597.6. We first read the spread as an
**88-point noise floor** — a bar to clear. That was wrong. Sorted by *games played*:

| games | 37 | 45 | 173 | 202 | 306 |
|---|---|---|---|---|---|
| score | 555.9 | 708.9 | 621.1 | 673.5 | 597.6 |

The two lowest-exposure copies are precisely the two extremes; the three at ≥173 games
span 75.9. Ratings are seeded at a 600 floor and random-walk toward truth as games
accumulate. A noise floor invites you to clear a bar; **a convergence curve tells you
two scores of unequal exposure are not comparable at all.** `[FIG-exposure]`

**4.2 Local evaluation of search agents is contaminated — a placebo control.** We ran
a sham search: an agent that calls the search API every turn and *discards the
result*, returning the heuristic's move, so it is behaviourally identical to baseline
by construction. In the mirror it read a benign 53.2%. Against asymmetric opponents
the same do-nothing arm swung matchups by up to **−39pp** (99% → 60%), because the
search calls perturb the shared engine RNG in our harness. Any local A/B of a search
agent is invalid unless the placebo is run alongside it. `[FIG-placebo]`

**4.3 Offline strength barely predicts ladder strength.** We built the first
discriminating offline panel — four public agents of *known* ladder score (739.7–933.8),
every one of which beats our champion, where all our prior scripted anchors read ≤6%. A
single-reference fit looked usable (R²=0.537); the full round-robin collapsed it to
**R²=0.004**. The panel ranks agents by matchup composition, not skill: the
highest-rated agent places 4th of 5 offline. `[FIG-calibration]`

**4.4 Exposure confounding — how we nearly published a +195-point result.** Our search
agent shipped ~15 seconds before a byte-identical heuristic control, which we treated
as decisive: same code age, same ladder conditions, one variable. It read **750.7 vs
555.9**, far outside the 88-point band of §4.1. **We never asked how many games each
number came from.** The API exposes it; in four months we never queried it.

| pair | exposure | search | control | Δ |
|---|---|---|---|---|
| placeholder determinization | **43 / 37 games** | 750.7 | 555.9 | **+194.8** |
| belief determinization | **311 / 306 games** | 571.8 | 597.6 | **−25.8** |

The +194.8 sits entirely inside the regime where identical code produced the full
153-point spread. The only exposure-matched, high-power test reads −25.8 — at power,
the search is **indistinguishable from the heuristic it wraps.** (We claim no
direction from −25.8: it is smaller than the ±76 residual spread identical code shows
at that exposure. Reading a sign out of sub-noise is the error this section exists to
document.) The same agent's headline score ran **776 → 628 → 572** across three reads
at rising exposure — converging, not fluctuating.

**The process lesson.** We had a pre-registered rule for exactly this comparison,
written a week earlier. Both reads came in and **the rule fired — and the rule was
wrong**, because it compared a frozen 43-game number to a converged 311-game one.
Pre-registration protects against post-hoc rationalization; it does not protect
against a confound the author could not see when writing the rule. We recorded it as
*fired, invalid, not executed*, and logged the reasoning before acting. Followed
mechanically, our own protocol would have shipped the weaker agent.

**Generality.** Nothing in §4.1 or §4.4 is specific to this game. Any leaderboard that
seeds new entries at a floor and updates on accumulated matches has this property, and
any competitor comparing two submissions' public scores without checking exposure is
reading noise. We think this is the most reusable thing we found.

---

## 5. Components that worked [~90 words]

- **Belief model:** archetype classifier, 92.3% held-out, **99.1% by turn 1** — used
  live for wall anticipation and for search determinization. `[FIG-belief]`
- **Φ v4 state value:** literature-driven 11-feature antisymmetric fitted eval, our
  best state-value signal, valuable as a gate baseline even though it did not transfer
  through search — which is itself the evidence that the leaf evaluator was never the
  bottleneck.
- **Eval-guided loss mining:** the honest consumer of a value function. Self-validated
  by rediscovering bugs we had already fixed, then used to find new ones.

---

## 6. Result, and what we are not claiming [~180 words]

**Our final agent is the hand-authored heuristic, at 597.6 over 306 ladder games**
(rank 3756/6721). We report it as champion because it is the agent our
highest-power measurement actually supports. We did not produce a learned agent that
beats it, and — after §4.4 — we do not claim a search win either. For two weeks we
believed we had one.

We are not claiming the learned methods are impossible here; we are claiming that
**nine of them, run with pre-registered kill rules, failed for two identifiable
structural reasons**, and that the reason this took four months to establish is that
three of our four evaluation instruments were lying in different directions.

What we offer instead of a winning agent: a placebo control that invalidates local
search A/Bs, a transfer function showing offline win rate is near-orthogonal to ladder
score, a convergence curve for the public leaderboard itself, and a documented case of
our own pre-registered rule firing incorrectly. On a problem where the organizers
warn that rule-based programming may not suffice, we think the most useful thing a
competitor can report is **why the obvious ways of knowing whether you improved do not
work here.**

---

## Attachments (where the depth goes)

| asset | contents |
|---|---|
| Public notebook | full nine-method ablation, all gate definitions + kill rules, the placebo harness, exposure-audit code |
| GitHub repo | `docs/report-log.md` — every experiment dated, with pre-registrations and retractions |
| Media gallery | the seven figures below |

## Figure list

| tag | content |
|---|---|
| FIG-deck | decklist (text) + both bake-off tiers |
| FIG-graveyard | nine-method ablation table |
| FIG-decouple | fidelity vs win rate across BC / DAgger / sequence arms |
| FIG-exposure | publicScore vs games played, five byte-identical ships |
| FIG-placebo | per-matchup swing from search-calls-alone |
| FIG-calibration | offline gElo vs publicScore, R²=0.004 |
| FIG-belief | archetype-inference accuracy by turn |

---
