# -*- coding: utf-8 -*-
"""Visual report generator for the discovery pipeline (version 4)."""

import os

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os, sys
if not os.path.exists("output/hypotheses.csv") or os.path.getsize("output/hypotheses.csv") < 50:
    print("No hypotheses for report - skipping step 5")
    sys.exit(0)

VERSION = "5_visual_report v4 (label-safe)"
OUT_DIR = "output"
FIG_DIR = os.path.join(OUT_DIR, "figures")
GATE = 3.0

PURPLE = "#7C3AED"
LILAC = "#A78BFA"
GRAY = "#9CA3AF"
DARK = "#1F2937"
COMPONENT_COLORS = [PURPLE, LILAC, GRAY, DARK]
COMPONENT_NAMES = ["LLM rubric", "Hard checks", "Novelty", "Cross-domain"]
COMPONENT_COLS = ["quality_llm", "quality_hard", "quality_novelty", "quality_cross"]


def short(text, limit=30):
    text = str(text).strip()
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "..."


def fig_scores(df):
    d = df.sort_values("quality_total", ascending=True)
    labels = [f"{short(a)} -> {short(b)}" for a, b in zip(d["paper_a_title"], d["paper_b_title"])]
    colors = [PURPLE if v == d["quality_total"].max() else GRAY for v in d["quality_total"]]

    fig, ax = plt.subplots(figsize=(10, 6.5))
    ax.barh(range(len(d)), d["quality_total"], color=colors)
    ax.set_yticks(range(len(d)))
    ax.set_yticklabels(labels, fontsize=8.5)
    for i, v in enumerate(d["quality_total"]):
        ax.text(v + 0.05, i, f"{v:.2f}", va="center", fontsize=8.5, color=DARK)
    gate_line = ax.axvline(GATE, color="crimson", ls="--", lw=1.2, alpha=0.8)
    ax.legend([gate_line], [f"gate = {GATE}"], loc="lower right", frameon=False, fontsize=9)
    ax.set_xlim(0, d["quality_total"].max() * 1.15)
    ax.set_xlabel("Total quality score")
    ax.set_title("Top hypotheses by total score", fontsize=13, fontweight="bold")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG_DIR, "scores.png"), dpi=150)
    plt.close(fig)


def fig_components(df):
    d = df.sort_values("quality_total", ascending=False).head(5).iloc[::-1]
    labels = [f"{short(a, 26)} -> {short(b, 26)}" for a, b in zip(d["paper_a_title"], d["paper_b_title"])]

    fig, ax = plt.subplots(figsize=(10, 6))
    left = [0.0] * len(d)
    for name, col, color in zip(COMPONENT_NAMES, COMPONENT_COLS, COMPONENT_COLORS):
        vals = d[col].astype(float).tolist()
        ax.barh(range(len(d)), vals, left=left, color=color, label=name)
        left = [l + v for l, v in zip(left, vals)]
    for i, (raw, tot) in enumerate(zip(left, d["quality_total"])):
        ax.text(raw + 0.25, i, f"Total {tot:.2f}", va="center", fontsize=9, fontweight="bold", color=DARK)
    ax.set_yticks(range(len(d)))
    ax.set_yticklabels(labels, fontsize=8.5)
    ax.set_xlim(0, max(left) + 3.4)
    ax.set_xlabel("Raw component scores (each 0-5)")
    ax.set_title("Top-5 hypotheses: what makes up the score", fontsize=13, fontweight="bold")
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=4, frameon=False, fontsize=9)
    fig.savefig(os.path.join(FIG_DIR, "components.png"), dpi=150, bbox_inches="tight")
    plt.close(fig)


def fig_map(df):
    fig, ax = plt.subplots(figsize=(10, 5.8))
    sc = ax.scatter(
        df["similarity"], df["quality_total"],
        c=df["quality_novelty"], cmap="Purples", s=90,
        vmin=1.0, vmax=5.0, edgecolor=DARK, linewidth=0.4, zorder=3,
    )
    cbar = fig.colorbar(sc, ax=ax, pad=0.02)
    cbar.set_label("Novelty (1-5)")

    ax.axhline(GATE, color="crimson", ls="--", lw=1.0, alpha=0.7, zorder=1)
    ax.text(0.02, 0.04, f"gate = {GATE}", transform=ax.transAxes, color="gray", fontsize=9)
    ax.set_xlabel("Pair similarity")
    ax.set_ylabel("Total quality score")
    ax.set_title("Run map: pair similarity vs hypothesis quality\n(darker dot = lower novelty)",
                 fontsize=12.5, fontweight="bold")

    # Leader callout: anchored INSIDE the axes (axes-fraction coords),
    # so it physically cannot reach the colorbar outside the plot area.
    i = df["quality_total"].idxmax()
    x, y = float(df.loc[i, "similarity"]), float(df.loc[i, "quality_total"])
    label = f"{short(df.loc[i, 'paper_a_title'], 26)} ->\n{short(df.loc[i, 'paper_b_title'], 26)} ({y:.2f})"
    ann = ax.annotate(
        label,
        xy=(x, y), xycoords="data",
        xytext=(0.98, 0.90), textcoords="axes fraction",
        ha="right", va="top",
        fontsize=9, color=PURPLE, fontweight="bold",
        arrowprops=dict(arrowstyle="->", color=PURPLE, lw=1.2),
        zorder=5,
    )
    fig.tight_layout()
    fig.savefig(os.path.join(FIG_DIR, "map.png"), dpi=150)

    # Self-check: callout must not overlap the colorbar and must stay inside the axes.
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    ann_bb = ann.get_window_extent(renderer)
    cb_bb = cbar.ax.get_window_extent(renderer)
    ax_bb = ax.get_window_extent(renderer)
    ok = (not ann_bb.overlaps(cb_bb)) and ax_bb.contains(ann_bb.x0, ann_bb.y0) and ax_bb.contains(ann_bb.x1, ann_bb.y1)
    plt.close(fig)
    return ok


def write_report(df):
    lines = ["# Discovery Engine - Visual Report", ""]
    lines.append(f"Generated: {pd.Timestamp.now():%Y-%m-%d %H:%M}")
    lines.append("")
    passed = int((df["quality_total"] >= GATE).sum())
    best = df.loc[df["quality_total"].idxmax()]
    lines.append("## Run summary")
    lines.append("")
    lines.append(f"- Hypotheses: **{len(df)}**")
    lines.append(f"- Passed the quality gate (>={GATE:g}): **{passed}/{len(df)}**")
    lines.append(f"- Average total score: **{df['quality_total'].mean():.2f}**")
    lines.append(
        f"- Leader: **{best['paper_a_title']}** -> **{best['paper_b_title']}** "
        f"(**{best['quality_total']:.2f}**)"
    )
    lines.append("")
    lines.append("## Figures")
    lines.append("")
    lines.append("![Total scores](figures/scores.png)")
    lines.append("")
    lines.append("![Score components](figures/components.png)")
    lines.append("")
    lines.append("![Run map](figures/map.png)")
    lines.append("")
    lines.append("## Top-5 hypotheses")
    lines.append("")
    top5 = df.sort_values("quality_total", ascending=False).head(5)
    for n, (_, r) in enumerate(top5.iterrows(), 1):
        lines.append(
            f"{n}. **{r['paper_a_title']}** ([paper A]({r['paper_a_url']})) -> "
            f"**{r['paper_b_title']}** ([paper B]({r['paper_b_url']})) - "
            f"total **{r['quality_total']:.2f}**, similarity **{r['similarity']:.3f}**"
        )
    lines.append("")
    path = os.path.join(OUT_DIR, "visual_report.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return path


def main():
    os.makedirs(FIG_DIR, exist_ok=True)
    df = pd.read_csv(os.path.join(OUT_DIR, "hypotheses.csv"))
    fig_scores(df)
    fig_components(df)
    ok = fig_map(df)
    report = write_report(df)
    print(VERSION)
    print(f"Done: {len(df)} hypotheses, average score {df['quality_total'].mean():.2f}")
    print(f"Figures -> {FIG_DIR}")
    print(f"Report  -> {report}")
    print("Leader label check (map.png):", "OK - no overlap with colorbar" if ok else "OVERLAP DETECTED - report back")


if __name__ == "__main__":
    main()
