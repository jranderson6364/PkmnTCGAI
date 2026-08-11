# Strategy Report — SUBMISSION DRAFT (2,000-word cap)

*The Kaggle Writeup body, compressed from `docs/strategy-report.md` (the working
source). Prose carries the argument; tables and figures carry the evidence; depth is
pushed to the attached notebook. Check length with `python tools/wordcount.py`.*

**Last updated:** 2026-08-11 (revision 2 — four-reviewer panel: added the agent
architecture and its own robustness data, replaced the "high-power null" with a
minimum-detectable-effect model, fixed the +194.8/153 arithmetic, the BT spread, the
prize math, and the Sacred Ash claim)
**Deadline:** Sep 13, 2026, 7:59 PM EDT · **Cap:** 2,000 words (penalty over)
**Hard constraint:** no Pokémon card art in any figure (stated disqualification risk)

---

## Title

**The Evaluator Is the Hard Part**

## Subtitle

*We built a placebo control and an exposure audit for this competition's own
leaderboard. They put its minimum detectable effect at ~150 rating points — larger
than any improvement we managed to engineer, including the one we announced.*

---

## Summary [~90 words]

| | |
|---|---|
| **Deck** | Alakazam single-prize control; `Powerful Hand` = 20 × hand size |
| **Agent** | Phase-keyed option scorer, 1,510 lines, belief-driven wall anticipation |
| **Ladder** | 597.6 over 306 games (identical copies span 597.6–673.5) |
| **Methods closed** | 9 learned arms, each on a pre-registered kill rule |
| **Contributions** | A search placebo control; a publicScore power model; a deck-vs-pilot separation |

---

## 1. The problem [~110 words]

Two-player imperfect information, where the hidden state that decides games is specific
rather than generic: **whether the opponent's Active holds one of the two Special
Energies that blank our only attack.** The action space is variable (2–50 legal options,
positional semantics), a turn is a sequence of sub-decisions, reward is win/loss across
~150 decisions, and a 10-minute clock makes timeout an instant loss. No
perfect-information state exists to search, which rules out vanilla AlphaZero and points
to determinization and belief-state methods.

One property dominated everything: **a strong hand-authored heuristic is cheap and hard
to beat.** The task is not "learn to play" but "learn to *exceed* a strong teacher."

---

## 2. The deck, co-designed with its pilot [~430 words · 20% axis]

**Powerful Hand places damage counters**, so it ignores Weakness, Resistance, damage
reduction *and* damage prevention. The only text that stops it is "prevent all effects
of attacks" — **Mist Energy** and **Rock Fighting Energy**. Nothing else in the format
is a wall, which is why Crustle's ex-blocking ability is irrelevant to us and why our
answer to being walled is energy removal rather than more damage.

Hand size is simultaneously our resource and our damage stat, so the deck runs no
Professor's Research and no Iono: they are damage cuts. The engine draws in small
increments instead — Kadabra +2 and Alakazam +3 on evolution, Dudunsparce's Run Away
Draw for 3.

**Key cards, and why each is there.**

- **Telepath Psychic ×4** (vs Basic Psychic ×2) — pays the attack cost *and* benches 2
  Abra on attach: energy and board development in one card.
- **Enriching Energy ×1 → Dudunsparce only.** It is Colorless and *cannot* pay Powerful
  Hand's cost, so it never goes on Alakazam. Run Away Draw shuffles Dudunsparce and the
  Enriching back, so the same ACE SPEC is re-attached and re-drawn all game.
- **Enhanced Hammer ×2** — the reactive answer to a wall (strip the Special Energy).
- **Genesect ×1 + Handheld Fan ×2** — the pre-emptive answer: the opponent cannot *play*
  their ACE SPEC at all. Against our largest matchup we bench Genesect before Rocky
  Energy exists; afterwards only Hammer answers.
- **Rare Candy ×3** — Abra → Alakazam, skipping Kadabra, when we must race.
- **Fezandipiti ex ×1** — a deliberate 2-prize liability in an otherwise single-prize
  list, accepted for Flip the Script (draw 3 after a KO).

**The trade, measured rather than asserted.** Prize-trade efficiency **2.35** — we take
2.35 prizes per prize conceded — bought at the cost of speed: **mean first attack turn
6.0 versus 2.4–4.5**, the slowest in the pool. Counter-exposure is thin and computable:
Crustle decks (7.8% of the field) carry a wall 35.8% of the time and the unrecognised
tail (21.3%) 29.0% — about **9% of games** carry a blank.

**The finding that came out of freezing the deck.** A pre-registered bake-off, five
decks, full round-robin, 200 games per pairing:

| tier | pilot | result |
|---|---|---|
| 1 | each deck's own pilot | Alakazam BT-Elo **1010** vs 577 next best (spread **433**); ≥93% vs every challenger |
| 2 | one fixed deck-agnostic greedy pilot | **all ten pairings 50/50**, BT spread **24**, deck-out rate 22% → **80%** |

Below a pilot-competence floor, deck identity never expresses at all — matches collapse
into deck-out races. **Deck strength is not a property of the deck; it is a property of
the deck–pilot pair.** Hence the co-design, and the first sign our instruments measured
something other than what we assumed.

**An owned miss:** Night Stretcher is the format's top winner-correlated card (+1556)
and we never ran it, though it fixes our worst failure mode — board-thinning, where 10
of 27 sampled losses end with no Alakazam-line Pokémon in play — *and* raises hand size
= damage. We found the lever and did not pull it.

---

## 3. The agent we ship [~250 words]

A 1,510-line hand-authored policy — the only thing here that survived contact with the
ladder. It scores every legal option and takes the argmax, so it degrades gracefully
when a situation is unmodelled.

- **Phase-keyed scoring.** The same option scores differently by game phase, because a
  bench-fill that is correct on turn 2 is wasted tempo on turn 12.
- **A tuned weight vector** over ~40 named features. A CEM search over 61,440 games did
  not beat the hand-set values — evidence the constants are near-optimal *for this
  policy class*, reported as the negative result it is.
- **Belief-driven wall anticipation.** An embedded archetype classifier (92.3%
  held-out, 99.1% by turn 1) drives it: against a likely wall carrier we hold Enhanced
  Hammer for the bench and savour Boss chip damage rather than commit a fueled attacker
  into a blank.
- **Threshold-then-stop draw discipline.** The agent draws to exactly
  `ceil(opponent HP / 20)` cards, then *suppresses further draw* — the most
  counter-intuitive rule in the deck, and the one a generic pilot never finds. Every
  long-game loss we mined was a self-inflicted deck-out holding 17–19 cards.
- **Override modes mined from real losses:** `desperation` (race rather than survive
  once the opponent is 1–2 prizes out), `rescue_mode` (develop before a non-lethal
  attack in the thinning regime — 19–22% recovery versus 7.9%), and a bench-target
  priority that stopped it retreating a fueled Alakazam for an empty Psyduck.
- **`_safe_return`**: every path returns a legal option on any exception. Timeout or
  crash is an instant loss; we never risked one.

---

## 4. The teacher wall: nine methods, measured [~330 words]

Each arm had a pre-registered hypothesis, threshold and kill rule written before the
run, n≥400 with seats alternated, against a frozen baseline.

| method | metric | result |
|---|---|---|
| Behaviour cloning | agreement / win | 74.9% / 17% |
| DAgger (2 rounds) | agreement / win | 81.9% / 16% |
| Sequence transformer | agreement / win | **83.0%** / 12.2% |
| Advantage-weighted SP | win vs teacher | 15.8% |
| Deep Monte-Carlo | win vs teacher | 2.5% → 8.25% |
| IQL | win vs teacher | below bar |
| Oracle critic | sign-acc (bar 65%) | 62.5% |
| AlphaZero-style SP | sign-acc | 0.566 vs 0.584 pre-train |
| ACAN | win vs heuristic | 48.5% |

*(Nine learned agents. Φ v4, our best fitted state value at 0.675 sign-accuracy, is an
evaluation function rather than an agent and is counted in §5, not here.)*

**Result 1 — fidelity and win rate are flat across the band we could reach.** From 74.9%
to 83.0% teacher agreement, win rate did not improve (12–17%). We claim a flat band, not
a trend: those numbers come from two different teachers at n=100 and n=400. Agreement in
the high 70s is nowhere near trajectory reproduction, so the failure is a small number
of game-deciding decisions that an aggregate fidelity number cannot see. An independent
competitor (public LB 1091) reports 25% for BC+PPO against their own heuristic on a
different deck — the wall is structural, not our bug.

**Result 2 — the sharpest one: a student could not even *reproduce* its teacher.** We
distilled the *search* rather than the heuristic, with a control on the same rig that
read +9.5pp; after subtracting the sham-placebo floor (§5) that edge is **+6.3 ± 8.4pp
— directional, not established.** ACAN captured none of it. The diagnostic that
predicted this does not depend on the control's size: the net's confidence was
uncorrelated with its correctness, and exact-match precision *fell* (0.119 → 0.054) as
training data grew. Mechanism: the search's choice conditions on belief-determinized
rollout information the student's features do not carry. Not can't-exceed-teacher —
**can't-reproduce-teacher.**

---

## 5. Two instruments for a leaderboard that misleads [~560 words]

**5.1 A placebo control for search agents.** We ran a *sham search*: an agent that calls
the search API every turn and **discards the result**, returning the heuristic's move —
behaviourally identical to baseline by construction. In the mirror it read a benign
53.2%. Against asymmetric opponents the same do-nothing arm moved matchups by up to
**39 points**, and — this is the mechanism — it moved them *toward 50% in both
directions*:

| opponent | heuristic | sham search (no override) | Δ |
|---|---|---|---|
| dragapult | 99% | 60.0% | **−39** |
| grimmsnarl | 31% | 40.0% | **+9** |
| abomasnow | 90% | 81.7% | −8 |

Helping what we lose and hurting what we win is the signature of injected noise, not of
better decisions. The search *calls* perturb the engine's shared RNG in our harness.
**Scoped honestly:** a ~3pp perturbation cannot flip a 0-of-50 sweep, so the
PIMC/ISMCTS/Φ-v4 closures in §4 stand; the result this actually invalidates is our own
+9.0pp endgame-search claim, **which we withdraw.** `[FIG-placebo]`

**5.2 An exposure audit, and a power model.** We uploaded one byte-identical
24,857-byte tarball (SHA-256 `acef3750…`) five times:

| games | 37 | 45 | 173 | 202 | 306 |
|---|---|---|---|---|---|
| score | 555.9 | 708.9 | 621.1 | 673.5 | 597.6 |

We first read this as an **88-point noise floor** — a bar to clear. Wrong: the two
lowest-exposure copies are the two extremes, while the three at ≥173 games span 75.9.
Ratings seed at a 600 floor and random-walk toward truth as games accumulate, so this is
not a floor but a **convergence curve** — and it yields a power model. From the three
high-exposure ships, σ̂ ≈ 39, giving SE ≈ 55 on a difference and a **minimum detectable
effect of ~154 points at 80% power.** `[FIG-exposure]`

**5.3 What the power model did to our best result.** We had shipped a 2-ply
conservative-override search ~15 seconds before a byte-identical heuristic control, and
announced **+194.8** (750.7 vs 555.9) as the project's first real ladder win. We never
asked how many games the numbers came from. Both sides had played ~40.

| pair | games/side | search | control | Δ | vs noise |
|---|---|---|---|---|---|
| placeholder determinization | ~40 | 750.7 | 555.9 | **+194.8** | 1.3 SE, p ≈ 0.20 |
| belief determinization | ~310 | 571.8 | 597.6 | **−25.8** | 0.5 SE, p ≈ 0.64 |

**Both are consistent with zero.** We do not claim the search is worthless — we claim
our best instrument cannot resolve it, and we can now say by how much: at an MDE of
~154 points, no single submission cycle buys enough exposure to measure a search
wrapper on this ladder. That same agent's headline read **776 → 628 → 572** across three
reads at rising exposure — converging, not fluctuating.

We had a pre-registered rule for this comparison. Both reads came in, **the rule fired,
and the rule was wrong** — it compared a frozen 43-game number to a converged 311-game
one. Pre-registration does not protect against a confound invisible when the rule was
written.

**Generality.** None of this is Pokémon-specific. Any leaderboard that seeds entries at
a floor and updates on accumulated matches behaves this way, and any competitor
comparing two public scores without checking exposure is reading noise.

---

## 6. Our own agent's consistency [~120 words]

The rubric asks about *our model's* consistency and its independence from specific
initial states and matchups — a different question from §5, and one we can answer:

| probe | result |
|---|---|
| Same agent, two independent 8-anchor gauntlet runs (200 games/anchor) | gElo **575 → 568**, Δ7 on a scale where random scores 5 |
| Going first vs going second, n=400 | 104–96 as P1, 99–101 as P2 — no seat asymmetry |
| Per-matchup spread across 8 anchors | 93–99% on seven; **one outlier at 33.9%** |

We report the outlier rather than the average. One archetype (Grimmsnarl — Punk Up
instant setup into our uniformly Dark-weak line) beats us **~75%**, and a scripted
counter-bot we wrote for it beats our champion 57.5%. That is the honest limit of this
deck's matchup independence: a single-attacker line with one Weakness is *structurally*
exposed, and no amount of piloting fixes it. We never addressed it.

---

## 7. Final agent, and its honest error bars [~150 words]

**Our final agent is the hand-authored heuristic at 597.6 over 306 ladder games**
(rank 3756/6721). By our own §5.2, byte-identical copies of it read 597.6–673.5 at
comparable exposure, so that is the interval, not the point.

It holds the final slot because it is the most-exposed submission, the search's
advantage is unverified, and re-shipping would reset exposure to the unmeasurable
regime. Candidly, the ordering was an **accident** — the backstop shipped 15 seconds
after the experiment, per a safety convention, not a decision.

The honest summary of four months: **noise was binding at the scale of the improvements
we could engineer (~25 points), never at the scale of the gap to the leaders (~550, or
3.6× the MDE).** That gap is real, measurable, and we did not close it. What we can hand
the next competitor is the pair of instruments that would have said so in week one.

---

## Attachments

| asset | contents |
|---|---|
| Public notebook | nine-method ablation, every gate + kill rule, the placebo harness, `tools/ladder_power.py` |
| GitHub repo | `docs/report-log.md` — every experiment dated, with pre-registrations and retractions |
| Media gallery | FIG-exposure, FIG-placebo |

## Figures

| tag | content | status |
|---|---|---|
| FIG-exposure | publicScore vs games played, five byte-identical ships | **built** |
| FIG-placebo | per-matchup swing from search-calls-alone | to build |
| FIG-calibration | offline rating vs publicScore, R²=0.004 | built (cut from body; tables suffice) |

---
