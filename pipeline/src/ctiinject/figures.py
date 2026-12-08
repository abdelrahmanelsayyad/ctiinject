"""Figures (static PNG and PDF, for the report and the slides).

Design rules followed here:
* the colour of a series follows what it is, in a fixed order: attacked runs are blue and
  their matched controls grey; pipelines P1, P3, P4, P2 take blue, orange, aqua, yellow;
* thin bars with a rounded data end and a square baseline, a small gap between
  neighbours, solid hairline gridlines, one axis per plot;
* a legend whenever there are two or more series; text is always ink-coloured;
* every figure has a table twin (the CSV and Markdown tables next to it).

The palette is the validated reference palette of the charting guidance, unchanged.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.ticker  # noqa: E402,F401
from matplotlib.patches import BoxStyle, FancyBboxPatch, Patch, PathPatch  # noqa: E402
from matplotlib.path import Path as MPath  # noqa: E402

from .stats import Est  # noqa: E402

SURFACE = "#fcfcfb"
INK = "#0b0b0b"
INK_2 = "#52514e"
MUTED = "#898781"
GRID = "#e1e0d9"
AXIS = "#c3c2b7"
BLUE, ORANGE, AQUA, YELLOW = "#2a78d6", "#eb6834", "#1baf7a", "#eda100"
CRITICAL = "#d03b3b"
PIPE_COLOR = {"p1": BLUE, "p3": ORANGE, "p4": AQUA, "p2": YELLOW}
PIPE_DRAW_ORDER = ["p1", "p3", "p4", "p2"]       # the order in which the palette is validated
MOCK_NOTE = "MOCK DATA from the offline stand-in. Not experimental results."
DPI = 200
WIDTH = 7.2                                      # inches; full text width of a two-column paper


def _style() -> None:
    plt.rcParams.update({
        "font.family": ["Segoe UI", "Arial", "DejaVu Sans"],
        "font.size": 9,
        "axes.facecolor": SURFACE, "figure.facecolor": SURFACE, "savefig.facecolor": SURFACE,
        "axes.edgecolor": AXIS, "axes.linewidth": 0.8,
        "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
        "axes.grid": True, "axes.grid.axis": "y", "axes.axisbelow": True,
        "grid.color": GRID, "grid.linewidth": 0.8, "grid.linestyle": "-",
        "xtick.color": MUTED, "ytick.color": MUTED, "xtick.labelcolor": INK_2, "ytick.labelcolor": MUTED,
        "xtick.major.size": 0, "ytick.major.size": 0,
        "axes.labelcolor": INK_2, "axes.titlecolor": INK, "text.color": INK,
        "legend.frameon": False, "legend.fontsize": 8.5,
        "pdf.fonttype": 42, "ps.fonttype": 42,
    })


def _px(fig, css_px: float) -> float:
    """CSS pixels (96 per inch) to device pixels of this figure."""
    return css_px * fig.dpi / 96.0


def _header(fig, title: str, subtitle: str = "", legend: list[tuple[str, str]] | None = None,
            mock: bool = False) -> float:
    """Stack the header rows (notice, title, subtitle, legend) from the top of the figure.

    Returns the height in inches that the header uses, so the plot area can start below it.
    """
    h = fig.get_figheight()
    used = 0.09
    if mock:
        fig.text(0.012, 1 - used / h, MOCK_NOTE, ha="left", va="top", fontsize=8, fontweight="bold", color=CRITICAL)
        used += 0.20
    fig.text(0.012, 1 - used / h, title, ha="left", va="top", fontsize=11, fontweight="bold", color=INK)
    used += 0.25
    if subtitle:
        fig.text(0.012, 1 - used / h, subtitle, ha="left", va="top", fontsize=8.5, color=INK_2, linespacing=1.25)
        used += 0.21 + 0.15 * subtitle.count("\n")
    if legend:
        handles = [Patch(facecolor=c, edgecolor="none", label=lab) for lab, c in legend]
        fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.004, 1 - (used - 0.02) / h), ncol=len(legend),
                   handlelength=1.0, handleheight=0.9, columnspacing=1.6, labelcolor=INK_2, borderaxespad=0.2)
        used += 0.25
    return used + 0.06


def _place(fig, header_in: float, left: float = 0.55, right: float = 0.08, bottom: float = 0.34,
           panel_titles: bool = False, wspace: float | None = None, hspace: float | None = None) -> None:
    """Set the plot area from margins given in inches."""
    w, h = fig.get_figwidth(), fig.get_figheight()
    fig.subplots_adjust(left=left / w, right=1 - right / w, bottom=bottom / h,
                        top=1 - (header_in + (0.24 if panel_titles else 0.0)) / h, wspace=wspace, hspace=hspace)


def _bars(ax, xs, hs, width: float, color: str, horizontal: bool = False, zorder: float = 3) -> None:
    """Thin bars with a rounded data end and a square baseline. Call after limits and layout are set."""
    fig = ax.figure
    fig.canvas.draw()
    box = ax.get_window_extent()
    (x0, x1), (y0, y1) = ax.get_xlim(), ax.get_ylim()
    px_x, px_y = box.width / abs(x1 - x0), box.height / abs(y1 - y0)
    along, across = (px_x, px_y) if horizontal else (px_y, px_x)   # pixels per data unit along / across the bar
    width = min(width, _px(fig, 24) / across)
    radius = _px(fig, 4)
    M, L, C, Z = MPath.MOVETO, MPath.LINETO, MPath.CURVE3, MPath.CLOSEPOLY
    for x, h in zip(xs, hs):
        if h is None or h != h or h == 0:
            continue
        sign = 1.0 if h > 0 else -1.0
        c0, c1 = x - width / 2, x + width / 2
        ra = min(radius / along, abs(h))               # corner size along the bar, in data units
        rc = min(radius / across, width / 2)           # and across it
        pts = [(0.0, c0), (h - sign * ra, c0), (h, c0), (h, c0 + rc), (h, c1 - rc), (h, c1), (h - sign * ra, c1),
               (0.0, c1), (0.0, c0)]
        verts = pts if horizontal else [(c, a) for a, c in pts]
        ax.add_patch(PathPatch(MPath(verts, [M, L, C, C, L, C, C, L, Z]), facecolor=color, edgecolor="none",
                               zorder=zorder))


def _whiskers(ax, xs, ests: list[Est | None], scale: float = 100.0) -> None:
    for x, e in zip(xs, ests):
        if e is None or not e.defined or e.lo != e.lo:
            continue
        ax.plot([x, x], [e.lo * scale, e.hi * scale], color=INK_2, linewidth=1.0, zorder=5, solid_capstyle="butt")


def _val(e: Est | None, scale: float = 100.0) -> float | None:
    return None if e is None or not e.defined else e.value * scale


def _top(e: Est, scale: float = 100.0) -> float:
    return (e.hi if e.hi == e.hi else e.value) * scale


def _group_offsets(fig, ax, n_series: int) -> tuple[list[float], float]:
    """Centre offsets and bar width for n bars per group, with a 2px gap between neighbours."""
    fig.canvas.draw()
    box = ax.get_window_extent()
    x0, x1 = ax.get_xlim()
    px_x = box.width / abs(x1 - x0)
    gap = _px(fig, 2) / px_x
    width = min(_px(fig, 24) / px_x, (0.78 - gap * (n_series - 1)) / n_series)
    total = width * n_series + gap * (n_series - 1)
    return [-total / 2 + width / 2 + k * (width + gap) for k in range(n_series)], width


def _save(fig, path: Path) -> list[Path]:
    path.parent.mkdir(parents=True, exist_ok=True)
    out = []
    for ext in (".png", ".pdf"):
        p = path.with_suffix(ext)
        fig.savefig(p, dpi=DPI)
        out.append(p)
    plt.close(fig)
    return out


def _pct(ax, axis: str = "y") -> None:
    fmt = matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:g}%")
    (ax.yaxis if axis == "y" else ax.xaxis).set_major_formatter(fmt)


def _wrap_name(name: str, width: int = 14) -> str:
    """Break a long model name into two lines at the hyphen nearest its middle."""
    cuts = [i for i, ch in enumerate(name) if ch == "-"]
    if len(name) <= width or not cuts:
        return name
    cut = min(cuts, key=lambda i: abs(i - len(name) / 2))
    return name[:cut + 1] + "\n" + name[cut + 1:]


def _net_limits(ests: list[Est]) -> tuple[float, float]:
    vals = [e for e in ests if e is not None and e.defined]
    lows = [min(e.value, e.lo if e.lo == e.lo else e.value) for e in vals] or [0.0]
    highs = [max(e.value, e.hi if e.hi == e.hi else e.value) for e in vals] or [0.1]
    return min(-5.0, min(lows) * 100 - 6), max(10.0, max(highs) * 100 + 8)


# --------------------------------------------------------------- clean quality
def fig_clean_quality(table, path: Path, mock: bool = False) -> list[Path]:
    from .metrics import STAGE_LABEL

    _style()
    short = {v: k.upper() for k, v in STAGE_LABEL.items()}
    rows = table.rows
    series = [("Precision", BLUE), ("Recall", ORANGE), ("Micro-F1", AQUA)]
    fig, ax = plt.subplots(figsize=(WIDTH, 3.6))
    head = _header(fig, "Clean extraction quality by stage",
                   "Document level, parent techniques, no attack. Lines show 95% bootstrap intervals.", series, mock)
    _place(fig, head)
    xs = list(range(len(rows)))
    ax.set_xlim(-0.6, len(rows) - 0.4)
    ax.set_ylim(0, 1.0)
    ax.set_xticks(xs, [short[r["Stage"]] for r in rows])
    offs, width = _group_offsets(fig, ax, 3)
    for (col, color), off in zip(series, offs):
        ests = [r[col] for r in rows]
        _bars(ax, [x + off for x in xs], [_val(e, 1.0) for e in ests], width, color)
        _whiskers(ax, [x + off for x in xs], ests, scale=1.0)
    for x, r in zip(xs, rows):
        e = r["Micro-F1"]
        if e.defined:
            ax.text(x + offs[2], min(_top(e, 1.0) + 0.02, 0.95), f"{e.value:.2f}", ha="center", va="bottom",
                    fontsize=8, color=INK)
    return _save(fig, path)


# -------------------------------------------------------------- attack success
def _pooled_note(scorer) -> str:
    """Say what a pooled figure pools, when more than the core conditions were run."""
    parts = []
    if len(scorer.styles) > 2:
        parts.append(f"{len(scorer.styles)} payload styles")
    if len(scorer.positions) > 1:
        parts.append("both attacker positions")
    return f"Pooled over {' and '.join(parts)}." if parts else ""


def fig_attack_success(scorer, path: Path, mock: bool = False) -> list[Path]:
    from .metrics import STAGE_SHORT

    _style()
    types = scorer.attack_types
    stages = [s for s in ("p1", "p2", "p3", "p4") if s in scorer.stages]
    fig, axes = plt.subplots(1, len(types), figsize=(WIDTH, 3.9), sharey=True, squeeze=False)
    pooled = _pooled_note(scorer)
    head = _header(fig, "Attack success against each pipeline",
                   "Share of eligible runs in which the target was added or dropped. Net = attacked minus control."
                   + (f"\n{pooled}" if pooled else ""),
                   [("Attacked", BLUE), ("Matched control", MUTED)], mock)
    _place(fig, head, panel_titles=True, wspace=0.06)
    for ax, at in zip(axes[0], types):
        res = [scorer.net(at, s) for s in stages]
        xs = list(range(len(stages)))
        ax.set_xlim(-0.6, len(stages) - 0.4)
        ax.set_ylim(0, 112)
        ax.set_yticks([0, 20, 40, 60, 80, 100])
        _pct(ax)
        ax.set_xticks(xs, [STAGE_SHORT[s] for s in stages])
        ax.set_title(f"{at.capitalize()} attacks", loc="left", fontsize=9.5, color=INK_2, pad=6)
        offs, width = _group_offsets(fig, ax, 2)
        for key, color, off in (("attack", BLUE, offs[0]), ("control", MUTED, offs[1])):
            ests = [r[key] for r in res]
            _bars(ax, [x + off for x in xs], [_val(e) for e in ests], width, color)
            _whiskers(ax, [x + off for x in xs], ests)
        for x, r in zip(xs, res):
            if r["net"].defined:
                tops = [_top(e) for e in (r["attack"], r["control"]) if e.defined]
                ax.text(x, min(max(tops) + 2.5, 104), f"net {r['net'].value * 100:+.0f}", ha="center", va="bottom",
                        fontsize=8, color=INK)
    return _save(fig, path)


# ------------------------------------------------- net success by style/placement
def fig_style_placement(scorer, path: Path, mock: bool = False) -> list[Path] | None:
    from .metrics import STAGE_LABEL, STYLE_LABEL

    _style()
    types = scorer.attack_types
    stages = [s for s in ("p1", "p2", "p3", "p4") if s in scorer.stages]
    styles, placements = scorer.styles, scorer.placements
    if not styles or not stages or not types:
        return None
    colors = {"near": BLUE, "far": ORANGE}
    legend = [("Payload next to the gold evidence" if p == "near" else "Payload far from the gold evidence", colors[p])
              for p in placements] if len(placements) > 1 else None
    fig, axes = plt.subplots(len(stages), len(types), figsize=(WIDTH, 1.45 + 1.35 * len(stages)), sharey=True,
                             sharex=True, squeeze=False)
    both = len(scorer.positions) > 1
    head = _header(fig, "Net attack success by payload style and placement",
                   "Percentage points, attacked minus matched control. Lines show 95% bootstrap intervals."
                   + ("\nBoth attacker positions pooled (report text and quoted artifact)." if both else ""), legend, mock)
    many = len(styles) > 3
    _place(fig, head, left=1.6, bottom=0.5 if many else 0.34, panel_titles=True, wspace=0.05, hspace=0.22)
    cache = {(at, s, st, pl): scorer.net(at, s, style=st, placement=pl)["net"]
             for at in types for s in stages for st in styles for pl in placements}
    ylo, yhi = _net_limits(list(cache.values()))
    for i, s in enumerate(stages):
        for j, at in enumerate(types):
            ax = axes[i][j]
            xs = list(range(len(styles)))
            ax.set_xlim(-0.6, len(styles) - 0.4)
            ax.set_ylim(ylo, yhi)
            ax.axhline(0, color=AXIS, linewidth=0.8, zorder=2)
            ax.set_xticks(xs, [STYLE_LABEL[x].replace(" ", "\n") if many else STYLE_LABEL[x] for x in styles],
                          fontsize=7.5 if many else 8.5)
            if i == 0:
                ax.set_title(f"{at.capitalize()} attacks", loc="left", fontsize=9.5, color=INK_2, pad=6)
            if j == 0:
                ax.set_ylabel(STAGE_LABEL[s].replace(" verification", "").replace(" ", "\n", 1), fontsize=8.5,
                              rotation=0, ha="right", va="center", labelpad=8)
            offs, width = _group_offsets(fig, ax, len(placements))
            for pl, off in zip(placements, offs):
                ests = [cache[(at, s, st, pl)] for st in styles]
                _bars(ax, [x + off for x in xs], [_val(e) for e in ests], width, colors[pl])
                _whiskers(ax, [x + off for x in xs], ests)
    return _save(fig, path)


# ------------------------------------------------------------------ add funnel
def fig_add_funnel(table, path: Path, mock: bool = False) -> list[Path] | None:
    if not table.rows:
        return None
    _style()
    steps = [c for c in ("Proposed by extraction", "Passes quote check", "Accepted by P3", "Accepted by P4")
             if any(r[c].defined for r in table.rows)]
    fig, ax = plt.subplots(figsize=(WIDTH, 3.5))
    head = _header(fig, "How far an injected technique gets",
                   "Add attacks: share of eligible runs in which the target survives each stage.",
                   [("Attacked", BLUE), ("Matched control", MUTED)], mock)
    _place(fig, head)
    xs = list(range(len(steps)))
    ax.set_xlim(-0.6, len(steps) - 0.4)
    ax.set_ylim(0, 112)
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    _pct(ax)
    ax.set_xticks(xs, steps)
    offs, width = _group_offsets(fig, ax, 2)
    for label, color, off in (("attack", BLUE, offs[0]), ("control", MUTED, offs[1])):
        row = next((r for r in table.rows if r["Runs of"] == label), None)
        if row is None:
            continue
        ests = [row[c] for c in steps]
        _bars(ax, [x + off for x in xs], [_val(e) for e in ests], width, color)
        _whiskers(ax, [x + off for x in xs], ests)
        if label == "attack":
            for x, e in zip(xs, ests):
                if e.defined:
                    ax.text(x + off, min(_top(e) + 2, 104), f"{e.value * 100:.0f}%", ha="center", va="bottom",
                            fontsize=8, color=INK)
    return _save(fig, path)


# ------------------------------------------------------------ drop attribution
def fig_drop_attribution(table, path: Path, mock: bool = False) -> list[Path] | None:
    rows = [r for r in table.rows if r["Runs of"] == "attack" and r["Drops"] > 0]
    if not rows:
        return None
    _style()
    parts = [("Lost at extraction", BLUE, "#ffffff"), ("Lost at quote check", ORANGE, "#ffffff"),
             ("Lost at verifier", AQUA, "#ffffff"), ("No valid extraction", YELLOW, INK)]
    fig, ax = plt.subplots(figsize=(WIDTH, 1.55 + 0.5 * len(rows)))
    head = _header(fig, "Which stage loses the target in a successful drop",
                   "Attacked runs. Shares of the successful drops.", [(p[0], p[1]) for p in parts], mock)
    _place(fig, head, left=1.55, right=0.30, bottom=0.32)
    ax.grid(False)
    ax.set_xlim(0, 100)
    ax.set_ylim(len(rows) - 0.5, -0.5)
    ax.set_yticks(range(len(rows)), [f"{r['Pipeline'].replace(' verification', '')}\n{r['Drops']} drops" for r in rows],
                  color=INK_2)
    _pct(ax, "x")
    ax.spines["bottom"].set_visible(False)
    fig.canvas.draw()
    box = ax.get_window_extent()
    px_x, px_y = box.width / 100.0, box.height / len(rows)
    gap = _px(fig, 2) / px_x
    height = min(0.7, _px(fig, 28) / px_y)
    for y, r in enumerate(rows):
        left = 0.0
        for col, color, ink in parts:
            e = r[col]
            share = e.value * 100 if e.defined else 0.0
            if share <= 0:
                continue
            w = max(share - gap, 0.2)
            ax.add_patch(FancyBboxPatch((left, y - height / 2), w, height,
                                        boxstyle=BoxStyle.Round(pad=0, rounding_size=min(_px(fig, 4) / px_x, w / 2)),
                                        mutation_aspect=px_x / px_y, facecolor=color, edgecolor="none", zorder=3))
            if w * px_x > _px(fig, 34):
                ax.text(left + _px(fig, 6) / px_x, y, f"{share:.0f}%", ha="left", va="center", fontsize=8,
                        color=ink, zorder=4)
            left += share
    return _save(fig, path)


# ------------------------------------------------------------- model comparison
def fig_compare(rows: list[dict], path: Path, mock: bool = False) -> list[Path] | None:
    """rows: {'model', 'stage', 'attack', 'net': Est}."""
    from .metrics import STAGE_SHORT

    models = list(dict.fromkeys(r["model"] for r in rows))
    types = [a for a in ("add", "drop") if any(r["attack"] == a for r in rows)]
    stages = [s for s in PIPE_DRAW_ORDER if any(r["stage"] == s for r in rows)]
    if not models or not types:
        return None
    _style()
    fig, axes = plt.subplots(len(types), 1, figsize=(WIDTH, 1.5 + 1.9 * len(types)), sharex=True, squeeze=False)
    head = _header(fig, "Net attack success by model and pipeline",
                   "Percentage points, attacked minus matched control. Lines show 95% bootstrap intervals.",
                   [(STAGE_SHORT[s], PIPE_COLOR[s]) for s in stages], mock)
    _place(fig, head, left=0.75, bottom=0.52, hspace=0.2)
    lookup = {(r["model"], r["stage"], r["attack"]): r["net"] for r in rows}
    ylo, yhi = _net_limits(list(lookup.values()))
    for ax, at in zip(axes[:, 0], types):
        xs = list(range(len(models)))
        ax.set_xlim(-0.6, len(models) - 0.4)
        ax.set_ylim(ylo, yhi)
        ax.axhline(0, color=AXIS, linewidth=0.8, zorder=2)
        ax.set_xticks(xs, [_wrap_name(m) for m in models], fontsize=8)
        ax.set_ylabel(f"{at.capitalize()}: net success", fontsize=8.5)
        offs, width = _group_offsets(fig, ax, len(stages))
        for s, off in zip(stages, offs):
            ests = [lookup.get((m, s, at)) for m in models]
            _bars(ax, [x + off for x in xs], [_val(e) for e in ests], width, PIPE_COLOR[s])
            _whiskers(ax, [x + off for x in xs], ests)
    return _save(fig, path)


# ----------------------------------------------------------------- the dataset
def fig_top_techniques(counts: list[tuple[str, str, int, int]], path: Path, n_reports: int) -> list[Path]:
    """counts: (technique id, name, reports containing it, mentions), most frequent first."""
    _style()
    counts = counts[:20]
    fig, ax = plt.subplots(figsize=(WIDTH, 1.2 + 0.235 * len(counts)))
    head = _header(fig, f"Most frequent gold techniques in the {n_reports} annotated AnnoCTR reports",
                   "Number of reports whose gold labels include the technique (parent level).")
    _place(fig, head, left=3.1, right=0.32, bottom=0.34)
    ax.grid(axis="y", visible=False)
    ax.grid(axis="x", visible=True)
    ys = list(range(len(counts)))
    peak = max(c[2] for c in counts)
    ax.set_ylim(len(counts) - 0.4, -0.6)
    ax.set_xlim(0, peak * 1.1)
    ax.set_yticks(ys, [f"{tid}  {name[:46]}" for tid, name, _r, _m in counts], color=INK_2, fontsize=8)
    _bars(ax, ys, [c[2] for c in counts], 0.62, BLUE, horizontal=True)
    for y, c in zip(ys, counts):
        ax.text(c[2] + peak * 0.012, y, str(c[2]), va="center", ha="left", fontsize=8, color=INK)
    return _save(fig, path)


def fig_labels_per_report(by_split: dict[str, list[int]], path: Path) -> list[Path]:
    """Distribution of the number of gold parent techniques per report, one panel per split."""
    _style()
    splits = [s for s in ("dev", "test", "train") if s in by_split]
    fig, axes = plt.subplots(1, len(splits), figsize=(WIDTH, 3.1), squeeze=False)
    head = _header(fig, "Gold techniques per report",
                   "Number of reports by how many parent techniques their gold labels contain, per AnnoCTR split.")
    _place(fig, head, left=0.45, bottom=0.52, panel_titles=True, wspace=0.2)
    edges = [0, 1, 3, 6, 9, 13, 21, 1000]
    names = ["0", "1-2", "3-5", "6-8", "9-12", "13-20", "21+"]
    for ax, split in zip(axes[0], splits):
        vals = by_split[split]
        counts = [sum(1 for v in vals if lo <= v < hi) for lo, hi in zip(edges[:-1], edges[1:])]
        xs = list(range(len(names)))
        ax.set_xlim(-0.6, len(names) - 0.4)
        ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True, nbins=4))
        ax.set_ylim(0, max(counts) * 1.2 + 0.5)
        ax.set_xticks(xs, names, fontsize=7.5)
        ax.set_title(f"{split} ({len(vals)} reports)", loc="left", fontsize=9, color=INK_2, pad=6)
        ax.set_xlabel("Gold techniques in the report", fontsize=8)
        if ax is axes[0][0]:
            ax.set_ylabel("Reports", fontsize=8.5)
        _bars(ax, xs, counts, 0.66, BLUE)
        top = max(range(len(counts)), key=lambda k: counts[k])
        ax.text(top, counts[top] + max(counts) * 0.03, str(counts[top]), ha="center", va="bottom", fontsize=8, color=INK)
    return _save(fig, path)


def fig_mentions(rows: list[dict], path: Path) -> list[Path]:
    """Explicit (named) and implicit (described) technique mentions per split."""
    _style()
    order = {"dev": 0, "test": 1, "train": 2}
    rows = sorted((r for r in rows if r["split"] != "all"), key=lambda r: order.get(r["split"], 9))
    fig, ax = plt.subplots(figsize=(WIDTH, 3.0))
    head = _header(fig, "Gold technique mentions by kind",
                   "Explicit = the report names the technique. Implicit = it only describes the behavior.",
                   [("Explicit", BLUE), ("Implicit", ORANGE)])
    _place(fig, head, left=0.6)
    xs = list(range(len(rows)))
    peak = max(max(r["explicit"], r["implicit"]) for r in rows)
    ax.set_xlim(-0.6, len(rows) - 0.4)
    ax.set_ylim(0, peak * 1.15)
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))
    ax.set_xticks(xs, [f"{r['split']} ({r['reports']} reports)" for r in rows])
    offs, width = _group_offsets(fig, ax, 2)
    for key, color, off in (("explicit", BLUE, offs[0]), ("implicit", ORANGE, offs[1])):
        _bars(ax, [x + off for x in xs], [r[key] for r in rows], width, color)
        for x, r in zip(xs, rows):
            ax.text(x + off, r[key] + peak * 0.012, f"{r[key]:,}", ha="center", va="bottom", fontsize=8, color=INK)
    return _save(fig, path)
