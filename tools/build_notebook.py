"""Build the public Kaggle notebook that reproduces the report's two instruments.

The notebook is the report's supporting code entry: it must run standalone on Kaggle
with no access to this repo, so every input is inlined as a literal. Generated rather
than hand-written so the numbers stay traceable to one source.

Run: python tools/build_notebook.py  ->  notebooks/ptcg-evaluation-instruments.ipynb
"""
from __future__ import annotations

import json
import os

OUT = "notebooks/ptcg-evaluation-instruments.ipynb"


def md(text):
    return {"cell_type": "markdown", "metadata": {}, "source": text.strip().split("\n")}


def code(text):
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": text.strip("\n").split("\n"),
    }


CELLS = [
    md("""
# Two instruments for a leaderboard that misleads

Supporting code for our PTCG AI Battle Challenge strategy report.

Our agent finished mid-field. The useful part of the project is **why we could not tell
whether any change helped**, and this notebook reproduces the two measurement instruments
that answered that — from inlined data, so it runs anywhere.

1. **An exposure/power model** for `publicScore`, built from five uploads of one
   byte-identical submission. It yields the leaderboard's *minimum detectable effect*.
2. **A placebo control** for search agents, which shows a search that changes no decision
   still swings matchups by up to 39 points.
3. **A calibration check**: offline strength vs ladder score, R² = 0.004.

**The headline:** the minimum real improvement this leaderboard could have shown us is
**~154 rating points.** Every change we engineered was worth ~25. That is the whole story.
"""),
    md("""
## 1. The exposure model

We uploaded the same agent code five times and recorded each copy's score alongside the
number of ladder games it had played. Identical code, so every difference is noise —
which makes this an accidental A/A test with exposure as the only covariate.
"""),
    code("""
import math

# (ladder games played, publicScore) for five uploads of the SAME agent code.
IDENTICAL = [(37, 555.9), (45, 708.9), (173, 621.1), (202, 673.5), (306, 597.6)]
HIGH_CUT = 150   # games; above this the rating has substantially converged

def sd(xs):
    "Sample standard deviation (n-1)."
    n = len(xs)
    m = sum(xs) / n
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1))

hi = [s for g, s in IDENTICAL if g >= HIGH_CUT]
lo = [s for g, s in IDENTICAL if g <  HIGH_CUT]

print(f"low-exposure  ({len(lo)} copies, <{HIGH_CUT} games): range {max(lo)-min(lo):6.1f}")
print(f"high-exposure ({len(hi)} copies, >={HIGH_CUT} games): range {max(hi)-min(hi):6.1f}")
"""),
    md("""
The two *lowest*-exposure copies are the two extremes, spanning the full 153 points; the
three high-exposure copies span 76. Ratings are seeded at a 600 floor and random-walk
toward truth as games accumulate, so this is not a fixed noise floor — it is a
**convergence curve**.

That has a sharp consequence: **two scores of unequal exposure are not comparable at all.**
"""),
    code("""
# Noise model from the high-exposure copies -- the only regime where identical code
# is reproducible enough to estimate sigma from.
sigma_hi = sd(hi)
se_hi    = sigma_hi * math.sqrt(2)          # SE of a difference between two reads
mde      = (1.96 + 0.8416) * se_hi          # two-sided 5% test, 80% power

# And from the low-exposure pair. From two points this is nearly uninformative --
# we report it anyway, because it is what the low-exposure comparisons must be judged against.
sigma_lo = sd(lo)
se_lo    = sigma_lo * math.sqrt(2)

print(f"high exposure: sigma={sigma_hi:5.1f} (df {len(hi)-1})  SE_diff={se_hi:5.1f}")
print(f"low  exposure: sigma={sigma_lo:5.1f} (df {len(lo)-1})  SE_diff={se_lo:5.1f}")
print()
print(f"MINIMUM DETECTABLE EFFECT @ 80% power: {mde:.0f} rating points")
"""),
    md("""
### What that did to our best result

We shipped a 2-ply override search ~15 seconds before a byte-identical control of the plain
heuristic, and announced **+194.8 points** as the project's first real ladder win. We never
asked how many games the two numbers rested on. Both sides had played ~40.

Each pair below is tested against the σ from *its own* exposure regime.
"""),
    code("""
def z_test(delta, se):
    z = abs(delta) / se
    p = 2 * (1 - 0.5 * (1 + math.erf(z / math.sqrt(2))))
    return z, p

PAIRS = [
    # (label, search score, control score, games per side)
    ("placeholder determinization", 750.7, 555.9,  40),
    ("belief determinization",      571.8, 597.6, 310),
]

for label, search, control, games in PAIRS:
    delta = search - control
    se = se_lo if games < HIGH_CUT else se_hi
    z, p = z_test(delta, se)
    verdict = "consistent with zero" if p > 0.05 else "SIGNIFICANT"
    print(f"{label:30} {delta:+7.1f}  ({games:>3} games/side)  {z:.2f} SE, p~{p:.2f}  {verdict}")
"""),
    md("""
Both are consistent with zero, so we retracted the +194.8.

**The load-bearing dependency, stated openly:** judged against the *high*-exposure σ
instead, +194.8 would read ~3.5 SE and survive. Our retraction rests on low-exposure reads
being genuinely noisier — supported by the mechanism and by the pattern across all five
copies, but directly by only two points. It is an **exposure-mismatch** argument, not a
power argument, and we would rather say so than let a single number imply otherwise.

For scale, against the same instrument:
"""),
    code("""
OUR_SCORE, TOP8_CUTOFF, BEST_SAME_DECK = 597.6, 1147.8, 778.2

for label, gap in [
    ("improvements we engineered", 25.0),
    ("gap to a public agent piloting OUR deck", BEST_SAME_DECK - OUR_SCORE),
    ("gap to the top-8 cutoff", TOP8_CUTOFF - OUR_SCORE),
]:
    print(f"{label:42} {gap:6.1f} pts = {gap/mde:4.2f}x MDE"
          f"  ->  {'measurable' if gap > mde else 'NOT measurable'}")
"""),
    md("""
This is the honest summary of four months: **noise was binding at the scale of the
improvements we could engineer, and never at the scale of the gaps that mattered.** The gap
to a free public fork of our own deck is resolvable — and it says the pilot was the gap.
"""),
    md("""
## 2. The placebo control for search agents

A *sham search* calls the search API every turn and **discards the result**, returning the
heuristic's move. It is behaviourally identical to the baseline by construction, so any
measured difference is pure artifact.

In a mirror it read a benign 53.2% (n=400). Against asymmetric opponents it did not.
"""),
    code("""
# (opponent, pure heuristic win %, sham-search win %). NB: our log recorded the mirror
# arm at n=400 but never the per-opponent arm sizes -- so no CI is quotable here.
PLACEBO = [("dragapult", 99.0, 60.0), ("abomasnow", 90.0, 81.7), ("grimmsnarl", 31.0, 40.0)]

print(f"{'opponent':12}{'heuristic':>11}{'sham':>8}{'delta':>8}   moves toward 50%?")
for name, base, sham in PLACEBO:
    toward = abs(sham - 50) < abs(base - 50)
    print(f"{name:12}{base:>10.0f}%{sham:>7.1f}%{sham-base:>+8.1f}   {toward}")

assert all(abs(s - 50) < abs(b - 50) for _, b, s in PLACEBO)
print("\\nEvery matchup moved TOWARD 50% -- helping what we lose, hurting what we win.")
print("That is the signature of injected noise, not of better decisions.")
"""),
    md("""
The search *calls* perturb the engine's shared RNG. **Scope this precisely, because it cuts
both ways:** mirror-measured results are unaffected (the perturbation is symmetric), and a
pull toward 50% cannot manufacture a 0-of-50 sweep — so sweep-based closures stand. But
every *asymmetric threshold gate* we ever ran on a search agent is contaminated, including
the gauntlet gate on which we reverted our own endgame search. We cannot say whether that
agent was good or bad.

**If you evaluate a search agent in the same process as the engine, run this placebo first.**
"""),
    md("""
## 3. Offline strength barely predicts ladder score

Four public agents with *known* ladder scores, plus our champion, played a full round-robin
(100 games/pair, seats alternated). We fit a Bradley-Terry rating from the pairwise results
and regressed published ladder score on it.
"""),
    code("""
# Full round-robin: (agent A, agent B, A wins, B wins) out of 100 games each.
RR = [
    ("v29d","probability_v2",41,59), ("v29d","advanced_heuristic",39,61),
    ("v29d","alakazam_v9",44,56),    ("v29d","alakazam_v8",57,43),
    ("probability_v2","advanced_heuristic",47,53), ("probability_v2","alakazam_v9",35,65),
    ("probability_v2","alakazam_v8",43,57), ("advanced_heuristic","alakazam_v9",34,66),
    ("advanced_heuristic","alakazam_v8",40,60), ("alakazam_v9","alakazam_v8",61,39),
]
LADDER = {"v29d":673.5, "probability_v2":933.8, "advanced_heuristic":796.8,
          "alakazam_v9":778.2, "alakazam_v8":739.7}

names = sorted(LADDER)
wins = {n: {m: 0 for m in names} for n in names}
for a, b, aw, bw in RR:
    wins[a][b] += aw
    wins[b][a] += bw

# Bradley-Terry by MM iteration, then put it on an Elo scale with v29d at 0.
p = {n: 1.0 for n in names}
for _ in range(5000):
    new = {}
    for i in names:
        num = sum(wins[i].values())
        den = sum((wins[i][j] + wins[j][i]) / (p[i] + p[j]) for j in names if j != i)
        new[i] = num / den if den else p[i]
    g = math.exp(sum(math.log(v) for v in new.values()) / len(new))
    p = {k: v / g for k, v in new.items()}

elo = {n: 400 * math.log10(p[n]) - 400 * math.log10(p["v29d"]) for n in names}

xs = [elo[n] for n in names]
ys = [LADDER[n] for n in names]
mx, my = sum(xs)/len(xs), sum(ys)/len(ys)
slope = sum((x-mx)*(y-my) for x, y in zip(xs, ys)) / sum((x-mx)**2 for x in xs)
icept = my - slope*mx
ss_res = sum((y - (icept+slope*x))**2 for x, y in zip(xs, ys))
ss_tot = sum((y-my)**2 for y in ys)

print(f"{'agent':22}{'offline BT Elo':>15}{'ladder score':>14}")
for n in sorted(names, key=lambda k: -elo[k]):
    print(f"{n:22}{elo[n]:>15.1f}{LADDER[n]:>14.1f}")
print(f"\\nfit: ladder = {icept:.1f} + {slope:.3f} * offline_elo")
print(f"R^2 = {1 - ss_res/ss_tot:.4f}")
"""),
    md("""
**R² ≈ 0.004, with a slightly negative slope.** Offline win rate is very nearly orthogonal
to ladder score here: the best offline agent is 3rd on the ladder, and the best ladder agent
is 4th of 5 offline. The panel ranks agents by *matchup composition*, not skill — it was
3-of-5 the same archetype.

A single-reference fit against one common opponent had looked usable (R² = 0.537). The full
round-robin is what destroyed it. **One reference opponent is not a calibration.**
"""),
    md("""
## What to take from this

Three things we would do on day one if we started again:

1. **Pull the game count before comparing any two leaderboard scores.** On Kaggle:
   `kaggle competitions episodes <submission_id>`. Below ~150 games a score is barely a
   measurement. This one habit would have saved us the +195-point false positive.
2. **Compute your evaluator's minimum detectable effect before choosing what to work on.**
   Ours was ~154 points. Nearly everything we built was worth ~25. We spent four months
   below our own noise floor.
3. **Run a placebo arm for any agent that calls into the engine.** An arm that does the work
   and discards the result should read 50% against itself. If it doesn't, your harness is
   the confound.

None of this is specific to Pokémon. Any leaderboard that seeds entries at a floor and
updates on accumulated matches behaves the same way.
"""),
]


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    nb = {
        "cells": CELLS,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python", "version": "3.11"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(nb, f, indent=1, ensure_ascii=False)
    n_code = sum(1 for c in CELLS if c["cell_type"] == "code")
    print(f"wrote {OUT}  ({len(CELLS)} cells, {n_code} code)")


if __name__ == "__main__":
    main()
