"""Noise model and minimum detectable effect for this competition's publicScore.

Built from the only clean control we have: five uploads of ONE byte-identical
submission tarball (SHA-256 acef3750...), whose scores differ solely by how many
ladder games each accumulated. See docs/report-log.md 2026-08-11.

This is the instrument behind the report's central claim. It answers "how large
must a real improvement be before this ladder could show it to us?" -- which is a
different and more useful question than "is our agent better?".

Run: python tools/ladder_power.py
"""
from __future__ import annotations

import math

# (games played, publicScore) for five ships of the SAME tarball. Counts are
# EPISODE_TYPE_PUBLIC lines only -- the 2026-08-11 numbers were each +3 too high
# (validation episode + 2 footer lines); refreshed 2026-08-15.
IDENTICAL = [(34, 555.9), (42, 708.9), (170, 621.1), (199, 673.5), (357, 590.2)]
HIGH_EXPOSURE_CUT = 150

# The same-minute search-vs-control pairs (search, control, ~games each side).
# The belief pair is listed at both exposures it was read at: the null replicates.
PAIRS = [
    ("placeholder determinization", 750.7, 555.9, 37),
    ("belief determinization @ ~305", 571.8, 597.6, 305),
    ("belief determinization @ ~353", 580.3, 590.2, 353),
]

GAP_TO_TOP8 = 1189.5 - 590.2


def sd(xs):
    """Sample standard deviation (n-1). Undefined for n < 2."""
    n = len(xs)
    if n < 2:
        return float("nan")
    m = sum(xs) / n
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1))


def report():
    hi = [s for g, s in IDENTICAL if g >= HIGH_EXPOSURE_CUT]
    lo = [s for g, s in IDENTICAL if g < HIGH_EXPOSURE_CUT]

    print("Identical code, five ships:")
    for g, s in IDENTICAL:
        tag = "high" if g >= HIGH_EXPOSURE_CUT else "LOW"
        print(f"  {g:>4} games  {s:>6.1f}   [{tag} exposure]")

    print(f"\nlow-exposure  (n={len(lo)}): range {max(lo)-min(lo):.1f}")
    print(f"high-exposure (n={len(hi)}): range {max(hi)-min(hi):.1f}")

    # Noise model from the high-exposure ships -- the only regime where identical
    # code is reproducible enough to estimate a standard deviation from.
    sigma = sd(hi)
    se_diff = sigma * math.sqrt(2)
    ci95 = 1.96 * se_diff
    # Two-sided 5% test, 80% power.
    mde = (1.96 + 0.8416) * se_diff

    print(f"\nHIGH-EXPOSURE NOISE MODEL (from {len(hi)} identical ships at >={HIGH_EXPOSURE_CUT} games)")
    print(f"  sigma_hat            {sigma:6.1f}   (only {len(hi)} points -- itself uncertain)")
    print(f"  SE of a difference   {se_diff:6.1f}")
    print(f"  95% CI on a diff     +/-{ci95:5.1f}")
    print(f"  MDE @ 80% power      {mde:6.1f}  <-- smallest real gain this ladder could show us")

    # Low-exposure: sigma from two points is nearly uninformative; state it as such.
    sigma_lo = sd(lo)
    se_lo = sigma_lo * math.sqrt(2)
    print(f"\nLOW-EXPOSURE (from {len(lo)} identical ships at <{HIGH_EXPOSURE_CUT} games)")
    print(f"  observed identical-code gap  {max(lo)-min(lo):6.1f}")
    print(f"  sigma_hat                    {sigma_lo:6.1f}   (2 points: nearly uninformative)")
    print(f"  SE of a difference           {se_lo:6.1f}")

    print("\nSEARCH-vs-CONTROL PAIRS, tested against the matching noise model:")
    for name, search, control, games in PAIRS:
        delta = search - control
        se = se_lo if games < HIGH_EXPOSURE_CUT else se_diff
        z = delta / se
        p = 2 * (1 - 0.5 * (1 + math.erf(abs(z) / math.sqrt(2))))
        print(f"  {name:30} delta {delta:+7.1f}  ({games:>3} games/side)")
        print(f"  {'':30}   {abs(z):.2f} SE, p ~ {p:.2f}  -> {'consistent with zero' if p > 0.05 else 'significant'}")

    print(f"\nFor scale: gap from our 590.2 to the top-8 cutoff = {GAP_TO_TOP8:.1f} points")
    print(f"  {GAP_TO_TOP8/mde:.1f}x the MDE -- the gap to the leaders IS resolvable;")
    print("  the ~25-point increments we engineered are NOT.")


if __name__ == "__main__":
    report()
