"""Render the Strategy-report figures to docs/figures/*.png.

Static PNGs for the Kaggle Writeup media gallery (no Pokemon card art -- text and
abstract charts only, per the competition's licensing constraint).

Palette is the validated categorical default (slots 1-3, which clear the all-pairs
CVD/normal-vision floors that scatter forms require). Single-series charts carry no
legend: the title names the series, and points are direct-labeled instead.

FIG-exposure    -- publicScore vs games played, five byte-identical submissions
FIG-calibration -- offline round-robin rating vs ladder publicScore (R^2 = 0.004)

Run: python tools/make_report_figures.py
"""
from __future__ import annotations

import csv
import math
import os

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

OUT = "docs/figures"

SURFACE = "#fcfcfb"
INK = "#0b0b0b"
INK_2 = "#52514e"
INK_MUTED = "#8a8880"
S1 = "#2a78d6"  # blue
S2 = "#eb6834"  # orange
GRID = "#e3e2dd"

# Five uploads of one 24,857-byte tarball, SHA-256 acef3750... (report-log 2026-08-15).
# Counts are EPISODE_TYPE_PUBLIC lines only; the 2026-08-11 figures were each +3 too
# high (they also counted the validation episode and two footer lines).
IDENTICAL = [(34, 555.9), (42, 708.9), (170, 621.1), (199, 673.5), (357, 590.2)]
SEED_FLOOR = 600.0
LOW_CUT = 100  # games; below this the rating has not converged

LADDER = {
    "v29d": 673.5,
    "probability_v2": 933.8,
    "advanced_heuristic": 796.8,
    "alakazam_v9": 778.2,
    "alakazam_v8": 739.7,
}

# Sham search: calls the search API every turn and DISCARDS the result, so the
# decision is byte-identical to the pure heuristic (report-log 2026-07-23).
# (opponent, pure heuristic %, placebo %)
PLACEBO = [("dragapult", 99.0, 60.0), ("abomasnow", 90.0, 81.7), ("grimmsnarl", 31.0, 40.0)]

# Learned arms measured on the SAME metric -- win rate vs the heuristic teacher.
# Value-signal arms (oracle critic, AlphaZero-style, IQL) use sign-accuracy and are
# deliberately excluded: plotting two metrics on one axis is what the table did wrong.
# (label, win %, is_override) -- the override arm starts at parity by construction.
ARMS = [
    ("Behaviour cloning", 17.0, False),
    ("DAgger (2 rounds)", 16.0, False),
    ("Advantage-weighted SP", 15.8, False),
    ("Sequence transformer", 12.2, False),
    ("Deep Monte-Carlo", 8.25, False),
    ("ACAN (override layer)", 48.5, True),
]


def _style(ax):
    """Recessive grid and axes; ink-coloured text."""
    ax.set_facecolor(SURFACE)
    ax.grid(True, color=GRID, linewidth=0.8, zorder=0)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(GRID)
    ax.tick_params(colors=INK_2, labelsize=9, length=0)


def _canvas(title, subtitle, left=0.105):
    """Figure with title/subtitle placed at figure level.

    tight_layout does not reserve room for a multi-line annotation above the axes,
    which silently clipped the title and overlapped the subtitle; explicit
    positioning with reserved top margin is predictable instead. `left` widens the
    gutter for charts with long categorical tick labels -- the title text is capped
    independently so a wide gutter cannot push it off the right edge.
    """
    fig, ax = plt.subplots(figsize=(8.4, 5.1), facecolor=SURFACE)
    fig.subplots_adjust(left=left, right=0.975, top=0.775, bottom=0.135)
    text_left = min(left, 0.105)
    fig.text(text_left, 0.955, title, fontsize=13, color=INK,
             fontweight="bold", ha="left", va="top")
    fig.text(text_left, 0.885, subtitle, fontsize=9.5, color=INK_2,
             ha="left", va="top", linespacing=1.5)
    _style(ax)
    return fig, ax


def bt_ratings(path="training/round_robin_matrix.csv"):
    """Bradley-Terry ratings (Elo scale, v29d = 0) from a pairwise win matrix."""
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    names = sorted({r["a"] for r in rows} | {r["b"] for r in rows})
    idx = {n: i for i, n in enumerate(names)}
    w = np.zeros((len(names), len(names)))
    for r in rows:
        w[idx[r["a"]], idx[r["b"]]] += int(r["a_wins"])
        w[idx[r["b"]], idx[r["a"]]] += int(r["b_wins"])

    p = np.ones(len(names))
    for _ in range(10000):
        new = np.zeros_like(p)
        for i in range(len(names)):
            den = sum(
                (w[i, j] + w[j, i]) / (p[i] + p[j])
                for j in range(len(names))
                if i != j and (w[i, j] + w[j, i]) > 0
            )
            new[i] = w[i].sum() / den if den > 0 else p[i]
        new /= np.exp(np.mean(np.log(new)))
        if np.max(np.abs(new - p)) < 1e-12:
            p = new
            break
        p = new

    elo = 400 * np.log10(p)
    return {n: elo[idx[n]] - elo[idx["v29d"]] for n in names}


def fig_exposure():
    fig, ax = _canvas(
        "Identical code, five submissions: the rating converges with exposure",
        "Every point is the same 24,857-byte tarball (SHA-256 acef3750…), uploaded five times.\n"
        "The two lowest-exposure copies are the two extremes.",
    )

    lo = [(g, s) for g, s in IDENTICAL if g < LOW_CUT]
    hi = [(g, s) for g, s in IDENTICAL if g >= LOW_CUT]

    # spreads are COMPUTED, not captioned by hand -- a data edit cannot silently
    # leave a stale number in the label (the 2026-08-15 refresh caught exactly that)
    for pts, colour in ((lo, S2), (hi, S1)):
        ys = [s for _, s in pts]
        xs = [g for g, _ in pts]
        label = f"{max(ys) - min(ys):.0f}-point spread"
        pad = 14
        ax.add_patch(
            plt.Rectangle(
                (min(xs) - pad, min(ys)),
                (max(xs) - min(xs)) + 2 * pad,
                max(ys) - min(ys),
                facecolor=colour,
                alpha=0.10,
                edgecolor=colour,
                linewidth=1.0,
                linestyle=(0, (4, 3)),
                zorder=1,
            )
        )
        ax.annotate(
            f"{label}\n({len(pts)} copies)",
            xy=(np.mean(xs), max(ys)),
            xytext=(0, 12),
            textcoords="offset points",
            ha="center",
            fontsize=9,
            color=colour,
            fontweight="bold",
            linespacing=1.4,
        )

    ax.axhline(SEED_FLOOR, color=INK_MUTED, linewidth=1.4, linestyle=(0, (5, 4)), zorder=2)
    ax.annotate(
        "600.0 seeding floor",
        xy=(6, SEED_FLOOR),
        xytext=(0, 6),
        textcoords="offset points",
        ha="left",
        fontsize=8.5,
        color=INK_MUTED,
    )

    for g, s in IDENTICAL:
        colour = S2 if g < LOW_CUT else S1
        ax.plot(g, s, "o", markersize=10, color=colour,
                markeredgecolor=SURFACE, markeredgewidth=2, zorder=4)
        ax.annotate(f"{s}", xy=(g, s), xytext=(0, -18), textcoords="offset points",
                    ha="center", fontsize=9, color=INK, fontweight="bold")

    ax.set_xlabel("ladder games played", fontsize=10, color=INK_2)
    ax.set_ylabel("publicScore", fontsize=10, color=INK_2)
    ax.set_xlim(0, max(g for g, _ in IDENTICAL) + 35)
    ax.set_ylim(520, 765)
    path = os.path.join(OUT, "fig-exposure.png")
    fig.savefig(path, dpi=200, facecolor=SURFACE)
    plt.close(fig)
    return path


def fig_calibration():
    elo = bt_ratings()
    names = list(LADDER)
    x = np.array([elo[n] for n in names])
    y = np.array([LADDER[n] for n in names])
    slope, intercept = np.polyfit(x, y, 1)
    pred = intercept + slope * x
    r2 = 1 - ((y - pred) ** 2).sum() / ((y - y.mean()) ** 2).sum()

    fig, ax = _canvas(
        "Offline strength does not predict ladder score",
        "Five agents, every pair played 100 games, seats alternated.\n"
        "The best offline agent ranks 3rd on the ladder; the best ladder agent ranks 4th of 5 offline.",
    )

    xs = np.linspace(-12, 108, 50)
    ax.plot(xs, intercept + slope * xs, color=S2, linewidth=2, zorder=3,
            label=f"round-robin fit  (R² = {r2:.3f})")

    ax.plot(x, y, "o", markersize=10, color=S1, markeredgecolor=SURFACE,
            markeredgewidth=2, zorder=4, label="agent (offline vs ladder)")

    offsets = {
        "v29d": (8, -4), "probability_v2": (10, -2),
        "advanced_heuristic": (10, 6), "alakazam_v9": (-10, 8),
        "alakazam_v8": (10, -12),
    }
    for n in names:
        dx, dy = offsets[n]
        ax.annotate(f"{n}\n{LADDER[n]}", xy=(elo[n], LADDER[n]),
                    xytext=(dx, dy), textcoords="offset points",
                    ha="left" if dx > 0 else "right", fontsize=8.8,
                    color=INK, linespacing=1.35)

    ax.set_xlabel("offline strength (Bradley-Terry Elo from a full round-robin, v29d = 0)",
                  fontsize=10, color=INK_2)
    ax.set_ylabel("ladder publicScore", fontsize=10, color=INK_2)
    ax.set_xlim(-18, 118)
    ax.set_ylim(630, 990)
    leg = ax.legend(loc="lower right", frameon=True, fontsize=9,
                    facecolor=SURFACE, edgecolor=GRID)
    for t in leg.get_texts():
        t.set_color(INK_2)

    path = os.path.join(OUT, "fig-calibration.png")
    fig.savefig(path, dpi=200, facecolor=SURFACE)
    plt.close(fig)
    return path, r2


def fig_placebo():
    """A do-nothing arm moves every matchup toward 50% -- the signature of noise."""
    fig, ax = _canvas(
        "A do-nothing search still moves every matchup toward 50%",
        "The sham arm calls the search API each turn and discards the result, so its move is\n"
        "identical to the heuristic's. The swing is pure RNG perturbation, not better play.",
        left=0.135,
    )

    ys = np.arange(len(PLACEBO))[::-1]
    height = 0.34
    for y, (name, base, sham) in zip(ys, PLACEBO):
        ax.barh(y + height / 2, base, height=height, color=S1, zorder=3,
                label="pure heuristic" if y == ys[0] else None)
        ax.barh(y - height / 2, sham, height=height, color=S2, zorder=3,
                label="sham search (no override)" if y == ys[0] else None)
        ax.annotate(f"{base:.0f}%", xy=(base, y + height / 2), xytext=(6, 0),
                    textcoords="offset points", va="center", fontsize=9,
                    color=INK, fontweight="bold")
        delta = sham - base
        ax.annotate(f"{sham:.1f}%   ({delta:+.0f} pts)", xy=(sham, y - height / 2),
                    xytext=(6, 0), textcoords="offset points", va="center",
                    fontsize=9, color=INK, fontweight="bold")

    ax.axvline(50, color=INK_MUTED, linewidth=1.4, linestyle=(0, (5, 4)), zorder=4)
    ax.annotate("50% — a coin flip", xy=(50, ys[0] + 0.52), xytext=(6, 0),
                textcoords="offset points", fontsize=8.5, color=INK_MUTED, va="bottom")

    ax.set_yticks(ys)
    ax.set_yticklabels([n for n, _, _ in PLACEBO], fontsize=10, color=INK)
    ax.set_xlabel("win rate vs opponent (%)", fontsize=10, color=INK_2)
    ax.set_xlim(0, 122)
    ax.set_ylim(-0.7, len(PLACEBO) - 0.25)
    ax.grid(axis="y", visible=False)
    leg = ax.legend(loc="lower right", frameon=True, fontsize=9,
                    facecolor=SURFACE, edgecolor=GRID)
    for t in leg.get_texts():
        t.set_color(INK_2)

    path = os.path.join(OUT, "fig-placebo.png")
    fig.savefig(path, dpi=200, facecolor=SURFACE)
    plt.close(fig)
    return path


def fig_graveyard():
    """Every standalone learned policy stalls far below the teacher it learned from."""
    fig, ax = _canvas(
        "Five learned policies, one ceiling: none approaches the teacher",
        "Win rate against the hand-authored heuristic each arm was trained from, every arm on the same\n"
        "metric. The one arm near parity is an override layer that starts there by construction.",
        left=0.235,
    )

    ys = np.arange(len(ARMS))[::-1]
    ax.axvspan(8.25, 17.0, color=S1, alpha=0.09, zorder=1)
    ax.annotate("the 8–17% band\nevery arm landed in", xy=(12.6, ys[0] + 0.45),
                xytext=(0, 0), textcoords="offset points", ha="center", va="bottom",
                fontsize=8.5, color=S1, fontweight="bold", linespacing=1.4)

    for y, (label, win, override) in zip(ys, ARMS):
        colour = S2 if override else S1
        ax.plot([0, win], [y, y], color=colour, linewidth=2, alpha=0.45, zorder=3)
        ax.plot(win, y, "o", markersize=11, color=colour, markeredgecolor=SURFACE,
                markeredgewidth=2, zorder=4)
        ax.annotate(f"{win:g}%", xy=(win, y), xytext=(9, 0), textcoords="offset points",
                    va="center", fontsize=9.5, color=INK, fontweight="bold")

    ax.axvline(50, color=INK_MUTED, linewidth=1.6, linestyle=(0, (5, 4)), zorder=5)
    ax.annotate("50% = teacher parity", xy=(50, ys[-1] - 0.42), xytext=(-8, 0),
                textcoords="offset points", ha="right", fontsize=8.5, color=INK_MUTED)

    ax.set_yticks(ys)
    ax.set_yticklabels([a[0] for a in ARMS], fontsize=9.5, color=INK)
    ax.set_xlabel("win rate vs the heuristic teacher (%)", fontsize=10, color=INK_2)
    ax.set_xlim(0, 62)
    ax.set_ylim(-0.8, len(ARMS) - 0.2)
    ax.grid(axis="y", visible=False)

    path = os.path.join(OUT, "fig-graveyard.png")
    fig.savefig(path, dpi=200, facecolor=SURFACE)
    plt.close(fig)
    return path


def main():
    os.makedirs(OUT, exist_ok=True)
    p1 = fig_exposure()
    p2, r2 = fig_calibration()
    p3 = fig_placebo()
    p4 = fig_graveyard()
    print(f"wrote {p1}")
    print(f"wrote {p2}  (R^2 = {r2:.4f}; report-log states 0.004)")
    print(f"wrote {p3}")
    print(f"wrote {p4}")
    assert math.isclose(r2, 0.004, abs_tol=0.002), f"R^2 drifted from the logged value: {r2}"
    # The finding is that the do-nothing arm moves matchups TOWARD 50% in both
    # directions; assert it so a data edit cannot silently break the claim.
    for name, base, sham in PLACEBO:
        assert abs(sham - 50) < abs(base - 50), f"{name} did not move toward 50%"
    print("OK figures match the logged numbers; placebo moves every matchup toward 50%")


if __name__ == "__main__":
    main()
