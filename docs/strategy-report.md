# Strategy Report — PTCG AI Battle Challenge (working draft)

*The Hackathon/Strategy-track writeup, assembled from `docs/report-log.md`. This
is the delivery channel for the 70% "model approach" score. Draft in progress;
prose being tightened, figures marked `[FIG-n]`.*

**Last updated:** 2026-08-15 (final ladder numbers. Champion restated at its
highest-exposure read — **590.2 over 357 games**, rank 3750/6830 — the σ̂/MDE model
refreshed to 42.1 / ≈167, the exposure-matched search null replicated at −9.9, all
episode counts corrected by −3, and §6 gains the final-ship decision. Thesis
unchanged: evaluation validity; the §3.2 search "breakthrough" stays retracted)
**Rubric it targets** (verbatim, `docs/competition-strategy.md`): 70% Model Score
(articulation + rationale; originality + technical soundness; *consistency under
repeated matches*; *avoids over-reliance on specific matchups/states*; competition
performance) · 20% Deck Score · 10% Report Score (structure + figures).

---

## Abstract

We set out to build a competitive agent for a partially-observable, variable-
action-space card game where the organizers themselves note that "rule-based
programming alone may not ensure a high ranking." Our central finding is a
methodological one: **on this problem, the binding constraint is not the learning
algorithm but the measurement.** We document (1) a graveyard of nine learned-
agent methods that each fail for a structural reason — a signal distilled from a
teacher cannot exceed it, and in the sharpest case cannot even *reproduce* a teacher
that conditions on hidden information the student's features do not carry; (2) **four**
independent, quantified measurement pathologies that explain why both offline *and
live* evaluation systematically misled us and, we argue, the field; and (3) the
consequence we consider our most important result — **we came within days of
reporting a +195-point "breakthrough" that does not exist.** A
*conservative-override* forward search, identified by mining public agents and
explained mechanistically against our own five failed search attempts, appeared to
score **776** on the live ladder against a **556** control. Measuring the *game
exposure* behind each score dissolved it: the winning read rested on 43 ladder games,
and the same architecture measured at 311 games reads **−25.8 against its own
byte-identical heuristic control.** The through-line is that every claim is backed by
a pre-registered trial — and that our most valuable results are the honest reversals
of our own earlier conclusions, including the headline one, caught by our own
discipline *before* publication rather than after.

---

## 1. Problem framing

The competition is a two-player, imperfect-information game: ~40% of the state
(opponent hand, both decks, prizes) is hidden, the action space is variable
(2–50 legal options per decision, with context-dependent semantics), turns are
sequences of sub-decisions, and reward is sparse (win/loss only). Formally a
POMDP. Two properties dominate method choice:

- **Sparse terminal reward + long horizon** (~30–50 turns, ~150 decisions/game)
  makes credit assignment hard for model-free RL.
- **A strong hand-authored heuristic is available and cheap.** This turns the
  problem from "learn to play" into "learn to *exceed* a strong teacher" — a
  materially harder and, as we show, differently-shaped problem.

The two scoring axes pull apart: the ladder (Simulation track) rewards raw win
rate; the Strategy track rewards the *method and its justification*. We treat the
report as the delivery channel for the 70% model-approach axis, per
report-driven development — every experiment logged the day it ran, with a
pre-registered hypothesis and decision rule.

---

## 2. Deck concept [20% axis]

*(To expand from the Stage 0c bake-off, `docs/report-log.md` 2026-07-03.)*

Alakazam single-prize control. Win condition: **Powerful Hand** (`damage = 20 ×
hand size`) — hand size is simultaneously the resource and the damage stat, which
makes card economy the central strategic tension and rules out the usual
draw-hard staples. Single-prize, non-ex: gives up one prize per KO but denies the
opponent the 2–3-prize swings that ex attackers concede. The deck was frozen via a
pre-registered bake-off (tier-1 as-piloted ≥93% vs four challengers; tier-2 fixed-
pilot ~50/50 — establishing that the deck's value is pilot-dependent, itself a
finding). `[FIG-deck]` decklist as text + the bake-off Bradley-Terry table.

---

## 3. The method: learning to exceed a strong teacher

### 3.1 The graveyard, and why it is one finding, not eight

We tested eight learned-agent methods, each pre-registered and gated:

| method | result vs the heuristic | why it closed |
|---|---|---|
| Behavioral cloning (MLP) | ~12–17% | imitation asymptotes *to* the teacher |
| DAgger (2 rounds) | fidelity 73→82%, win-rate flat | on-policy correction doesn't lift win-rate |
| Advantage-weighted self-play (AWR) | 11–16% | value head saturates ±1; no per-decision advantage |
| PIMC search | 0W-50L | leaf-value signal too weak |
| Belief-ISMCTS | 0W-50L | same |
| Endgame-gated rollout search | reverted | (see §4 — measurement) |
| Sequence-transformer BC | fidelity 83% / win-rate 12% | fidelity and win-rate *decouple* |
| DMC (round 3→6) | 2.5%→8.25%, then negative slope | more data made it worse |
| AlphaZero-style self-play + MCTS+value-net | ~20–24% vs heuristic | value net can't beat the teacher it's trained from |
| Action-conditioned advantage net (ACAN) | 48.5% vs heuristic (search control: 59.5%) | can't *reproduce* the search — its label conditions on hidden rollout info the student can't see |

**These are one result.** Every method builds its signal — a cloned policy, a
fitted value, a self-play target — from the teacher or from self-play against the
same checkpoint, and therefore **cannot exceed the teacher by construction or by
empirical closure.** ACAN sharpens this: it distilled the *search* (which is
genuinely above the heuristic — the positive control confirms +9.5pp in the same
rig), yet still captured none of the gain, because the search's choice of *which*
action encodes belief-determinized rollout outcomes that are **not a function of the
student's state+action features.** The wall is not always "can't exceed the teacher";
here it is **"can't reproduce a teacher that conditions on information you don't
have."** A first-class negative — the architecture axis (action-conditioned scoring,
the one the official sample and strongest public nets use) was the last untried
structural lever, and it closes for a reason specific to imperfect-information games.
En route, a quantified lesson that outranks the closure itself: the binding
constraint was **representation, not algorithm or scale** — the first action
descriptor made 77% of candidates byte-identical to another candidate, and fixing
that (not more data) was what moved the net off chance; exact-action precision then
*fell* 0.119→0.054 as data grew 4k→30k, the signature of a representational ceiling
rather than an undertraining one. A second architecture (the sequence transformer) independently
reproduced the fidelity/win-rate *decoupling*: past the mid-70s%, higher
per-decision accuracy stops converting to wins — evidence the ~12–17% ceiling is
not primarily a per-decision-accuracy problem. `[FIG-graveyard]` the ablation
table; `[FIG-decouple]` fidelity vs win-rate across BC/DAgger/sequence arms.

### 3.2 The apparent breakthrough: conservative-override search

> **Read this section together with §4.4.** Everything below describes a real
> mechanism, a real public-agent finding, and a real engineering artifact — and
> a ladder result that **we subsequently retracted.** We have deliberately left
> the reasoning intact rather than rewriting history, because how convincing it
> looked is the point: this was our best-supported positive result, and it was
> wrong for a reason no amount of care *inside* the experiment would have caught.

The escape came not from a new learning algorithm but from reading the public
leaderboard. The strongest public agent on our own deck (778.2) is a heuristic
*plus a forward search*; an isolation test (its `USE_SEARCH` switch off) showed its
bare heuristic *ties ours* — **its entire edge is the search.** Yet our own five
search attempts had all closed negative. The reconciling insight is structural:

> Every failed attempt **replaced** the policy with the search (the tree picks the
> move). The winning recipe is a **conservative override**: the heuristic drives
> every turn, and the search only *vetoes* its choice when a bounded 2-ply
> look-ahead shows a clearly better line (≥ half-a-prize margin). The override is
> ≥ the heuristic by construction — it preserves plan coherence, which the
> policy-replacement wrapper destroys.

We built it on our own heuristic and belief model (not the public code):
belief-determinized opponent decks, greedy-completed turns, a minimax ply-2, and a
leaf value that includes hand size (our win condition — without it the search
traded away tempo and collapsed our best matchups). Shipped to the live ladder:
**750.7**, then **776.2** after upgrading placeholder determinization to belief
determinization — apparently the top of our deck's public range and the first agent
in the project to exceed the plain heuristic on the ladder. Each variant was shipped
within ~15 s of a byte-identical copy of the plain heuristic as a same-minute
control, which we believed at the time was the tightest ladder A/B the project had
ever run: **750.7 vs 555.9, a +194.8 gap.**

**This result did not survive. §4.4 shows why, and it is not a subtle statistical
quibble — the +194.8 was computed from 43 ladder games.** `[FIG-override]` override
vs replacement, decision-flow.

**A negative that sharpens the story:** we then tested whether a *learned* value
function (Φ v4, our best fitted state-value) sharpens the search as its leaf eval.
It did not (51.2%, null) — the leaf eval is not the bottleneck for a shallow
search. So the win is the *structure* (override) and the *opponent model* (belief),
not a learned evaluator.

---

## 4. Measurement integrity — why offline evaluation misled us

This is the report's technical core, and the axis the rubric rewards directly
("consistency under repeated matches; avoids over-reliance on specific matchups").
We quantified four distinct pathologies, each of which had already caused a wrong
conclusion earlier in the project — the fourth of which invalidated our own
headline result.

### 4.1 The live evaluator has no fixed noise floor — it has a convergence curve
Two **byte-identical** submissions (verified: one 24,857-byte tarball, SHA-256
`acef3750…`, uploaded twice 13 s apart) scored **708.9 and 620.5** — an
**88-point spread on identical code.** This was an A/A control we ran without
meaning to, and we initially read it as a *noise floor*: a fixed band that any real
ladder claim must clear.

**That reading was wrong, and the correction is §4.4.** We eventually shipped the
same tarball five times and measured the games behind each score. The spread is not
a floor — it is a function of **exposure**, because the rating is seeded at a 600.0
floor and random-walks toward its true value as games accumulate:

| games played | publicScore (identical code) |
|---|---|
| 34 | 555.9 |
| 42 | 708.9 |
| 170 | 621.1 |
| 199 | 673.5 |
| 357 | 590.2 |

**The two lowest-exposure copies are precisely the two extremes**, spanning the full
153 points; the three copies at ≥170 games span 83.3 (σ̂ = 42.1, SE of a difference
59.5, MDE ≈ 167 at 80% power). A "noise floor" invites you to
clear a bar; a convergence curve tells you that **two scores of unequal exposure are
not comparable at all**, which is a much stronger and much more inconvenient claim.

**The demonstration we did not have to construct.** At the ladder's close we
re-shipped this same agent one final time. Twenty minutes later our public standing
read **770.0, rank 1162 / 6831** — up **+179.8 points and 2,588 places** from
590.2 / 3750. The new submission had played **two games**, and it is
content-identical to the copy already sitting at 590.2 (`diff -r`, same
`main.py`, same `deck.csv`). Nothing about the agent changed; only its exposure did.
We had registered our refusal of that number in writing *before* pulling it, which
is the only reason it reads as evidence here rather than as a result we would have
been tempted to keep. It also settles a rule we could not previously observe: the
team score tracks the **most recent** submission, not the best of the counting pair.
The uncomfortable corollary is that **our own final public standing is itself a
low-exposure read** — the ladder closed with that copy far short of 357 games — so we
neither claim it nor disown it, and we report the converged 590.2 instead.
`[FIG-exposure]` publicScore vs games played, five byte-identical submissions.

### 4.2 Local search evaluation is contaminated — a placebo control
Following a public notebook's lead, we ran a **sham-search placebo**: an agent that
runs the search API every turn and *discards the result*, returning the pure
heuristic's move (behaviorally identical by construction). In the mirror it read a
benign 53.2%. But extended to **asymmetric** opponents it exposed a large hidden
confound: the search calls alone — changing *no decision* — swing matchups by up to
**−39pp** (dragapult 99%→60%), because the search API perturbs the shared engine
RNG in our local harness. **This voids all local evaluation of search agents
against the real field**, and corrects our own over-confident "harness is clean"
conclusion from six entries earlier. We concluded it was a *local-engine* artifact
only, on the grounds that the same agent scored 776 on Kaggle — a piece of reasoning
that §4.4 also retracts, and which illustrates how one unsound measurement props up
another. `[FIG-placebo]` per-matchup swing from search-calls-alone.

### 4.3 Offline strength does not predict ladder strength — a calibration collapse
We assembled the project's first discriminating offline panel: four public agents
of *known* ladder score (739.7–933.8), every one of which beats our champion (all
prior anchors read ≤6%). A single-reference fit looked usable (R²=0.537), but a
full round-robin **collapsed it to R²=0.004** — offline win rate is nearly
*orthogonal* to ladder score, because the panel is archetype-skewed and ranks
agents by matchup composition rather than skill (the highest-ladder agent, a
Lucario deck, ranks 4th of 5 offline). This is Design Principle #1 ("offline
overrates") converted from a slogan into a measured transfer function with an error
bar. `[FIG-calibration]` gElo vs publicScore, R²=0.004.

### 4.4 Exposure confounding — how we nearly reported a +195-point result that does not exist

This is the pathology that cost us our headline finding, and we report it in full.

The §3.2 search agent shipped alongside a byte-identical copy of the plain heuristic
as a same-minute control. We treated this as decisive: same code age, same ladder
conditions, control differing *only* in the search wrapper. It read **750.7 vs
555.9 (+194.8)** — far outside the 88-point A/A band of §4.1, and we wrote it up as
the project's first real ladder win.

**We never asked how many games each number was computed from.** The Kaggle API
exposes it (`competitions episodes <submission_id>`), and we had never queried it in
four months. When we did:

| pair | exposure | search variant | heuristic control | Δ |
|---|---|---|---|---|
| placeholder determinization | **40 / 34 games** | 750.7 | 555.9 | **+194.8** |
| belief determinization | **308 / 303 games** | 571.8 | 597.6 | **−25.8** |
| belief determinization, re-read 4 days later | **349 / 357 games** | 580.3 | 590.2 | **−9.9** |

Two facts collapse the result:

1. **The +194.8 sits entirely inside the low-exposure regime where identical code
   produced the full 153-point spread** (§4.1). Both sides of that pair had played
   ~40 games. It is not a measurement of the search; it is a measurement of the
   convergence curve.
2. **Both exposure-matched tests read null.** The belief-determinized variant and its
   byte-identical control played ~310 games each, then ~350 each four days later,
   reading **−25.8** and then **−9.9** (0.5 and 0.2 SE) — the regime where identical
   code is reproducible to ±117. At the best power we could obtain, the
   conservative-override search is **indistinguishable from the plain heuristic it
   wraps.** We deliberately do not read a direction from either number: both are far
   smaller than the residual spread we measured on identical code, and inferring
   "slightly worse" would be the exact error this section exists to document. That
   the two readings disagree in magnitude by 16 points is itself that residual.

Two corollaries followed. First, the *search variant's* headline score was never stable:
it read **776.2 → 628.0 → 571.8 → 580.3** across four reads at monotonically increasing
exposure — converging, not fluctuating. Every "776" in an earlier draft of this report
was a low-exposure artifact. **The champion figure we defend is the heuristic's 590.2
at n=357**, its highest-exposure read and the one the leaderboard scores us on.
Second, we discovered that **a submission displaced from the two counting slots stops
playing entirely and freezes.** We had cited the 750.7 as "stable across two reads
three days apart" — it was stable because it was *dead*, having played 2h33m before
being displaced. We had mistaken a frozen number for a converged one.

**The process point, which we think is the transferable one.** We had a
pre-registered decision rule for this exact comparison, written a week earlier: *if
the belief variant stays ≥50 below the placeholder variant on two consecutive reads,
re-ship the placeholder.* Both reads came in. **The rule fired — and the rule was
wrong**, because it compared a frozen 43-game number to a converged 311-game number.
Pre-registration protects against *post-hoc* rationalization; it does not protect
against a confound the author could not see at authoring time. The rule was recorded
as *fired, invalid, and not executed*, with the reasoning logged before any action —
and had we followed our own protocol mechanically, we would have shipped the weaker
agent on the strength of 43 games. `[FIG-exposure-pairs]` the two same-minute pairs
at their true exposures.

---

**The unifying lesson:** on this competition, the evaluator is the hard part.
Four independent pathologies — an exposure-dependent live rating, a matchup-specific
serialization confound, a composition-dependent offline calibration, and the
exposure confounding that combined them into a false positive — each produced a wrong
conclusion until it was isolated, and the last one produced our *best-supported*
wrong conclusion. Our most valuable methodological contribution is not any single
agent; it is the discipline that caught these, and the honesty that reversed our own
conclusions — including the one we most wanted to be true — in public.

---

## 5. Components that worked (even where the end-to-end arm didn't)

- **Belief model:** archetype classifier, 92.3% held-out, 99.1% by turn 1 — used
  live for wall anticipation and for search determinization. (An earlier draft
  credited the placeholder→belief upgrade with +26 ladder points; per §4.4 that
  comparison was between two low-exposure reads and is withdrawn. The classifier's
  held-out accuracy stands on its own offline evidence.) `[FIG-belief]`
  accuracy-by-turn.
- **Φ v4 state-value:** literature-driven 11-feature antisymmetric fitted eval,
  the project's best state-value signal (0.675) — valuable as a gate baseline even
  though it did not transfer through search.
- **Disagreement mining** against a byte-identical stronger pilot of our own deck:
  a clean method that localized where our piloting differed from a +105-point pilot.

---

## 6. Results, and honest limitations

**Result, stated at the exposure it was measured at:** our final agent is **v29d,
the hand-authored heuristic**, at **590.2 publicScore over 357 ladder games**
(rank 3750 / 6830; top-8 cutoff 1189.5). The conservative-override search held the
second counting slot at **580.3 over 349 games** — i.e. we measured it against a
byte-identical heuristic control at matched exposure and **found no improvement**
(§4.4; the gap is smaller than the spread identical code shows at that exposure, so
we claim no direction, only the absence of a gain). We report the heuristic as the
champion because it is the agent the highest-power measurement we possess supports.

**The final ship, and why it was one copy and not two.** At close we re-shipped the
heuristic's exact bytes once, which evicted the search variant from the counting pair
while leaving the 357-game read inside it. This was chosen over the newer working
tree, whose one uncommitted heuristic edit had **failed its own pre-registered gate**
(33.9% vs a 42.5% baseline) and was never reverted: with an MDE of ~167 points and
every candidate difference under 16, the ladder could not discriminate the
candidates, so **gate status rather than score was the defensible tie-break** — an
application of §4's own thesis to our last decision. We pre-committed in writing that
the fresh copy's score would not replace 590.2 — and then it read 770.0 on two games
(§4.1), which is why that pre-commitment was worth making rather than merely worth
saying. One caveat we owe the reader: since the score follows the latest submission
rather than the pair's best, the "keep the 357-game read as a floor" half of our
one-copy rationale was worthless; only the eviction argument did any work. The
decision was right, half its reasoning was not, and we would rather print that than
tidy it.

**Limitations, stated plainly.** Two, and we decline to soften either.

*We did not produce a genuinely learned ladder agent.* Every learning arm hit the
can't-exceed-teacher wall, and in the sharpest case (§3.1) could not even reproduce
the teacher. We argue from the AlphaZero-push precedent and the null leaf-eval probe
that the remaining learned path (deep search + trained value net) is a
low-probability gamble rather than an expected win.

*We also did not produce a search win.* For roughly two weeks we believed we had —
it is the result this report was originally built around — and §4.4 documents how the
claim died. This leaves us with no agent that beats a well-tuned heuristic on this
ladder, which is a negative headline result, and we would rather publish it than a
+195-point number we can no longer defend.

**What we claim instead.** The contribution is the *evaluation methodology*: nine
learned methods closed against pre-registered kill rules, four quantified
measurement pathologies (an exposure-dependent live rating, an RNG-contaminated
local harness caught by a sham-search placebo, an offline panel that collapses to
R²=0.004 against ladder score, and the exposure confounding that combined them into
a false positive), and a documented instance of our own pre-registered rule firing
*incorrectly* and being caught. On a problem where the organizers note that
"rule-based programming alone may not ensure a high ranking," we think the most
useful finding a competitor can report is a rigorous account of **why the obvious
ways of knowing whether you have improved do not work here** — and what does.

---

## Figure list (to produce)

| tag | content | source |
|---|---|---|
| FIG-deck | decklist (text) + bake-off BT table | report-log 2026-07-03 |
| FIG-graveyard | 9-method ablation table | §3.1 |
| FIG-decouple | fidelity vs win-rate, BC/DAgger/seq | report-log 2026-07-09 |
| FIG-override | override-vs-replacement decision flow | §3.2 |
| **FIG-exposure** | **publicScore vs games played, 5 byte-identical ships (the convergence curve)** | **report-log 2026-08-11** |
| **FIG-exposure-pairs** | **the two same-minute search/control pairs at their true exposures (+194.8 @ ~40 games vs −25.8 @ ~310)** | **report-log 2026-08-11** |
| ~~FIG-ladder~~ | ~~ladder trajectory 673→750→776~~ — **cut, plots retracted low-exposure reads** | — |
| ~~FIG-aa~~ | ~~the 88-point identical-code A/A~~ — **superseded by FIG-exposure** | — |
| FIG-placebo | per-matchup swing from search calls alone | report-log 2026-07-23 |
| FIG-calibration | gElo vs publicScore, R²=0.004 | round_robin_matrix.csv |
| FIG-belief | archetype accuracy-by-turn | report-log 2026-07-04 |

---
