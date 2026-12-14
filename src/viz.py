"""viz.py – Lab 7: NumPy calculations and plots.

WHAT GOES HERE
    Functions that turn results into figures (Matplotlib) and fast array
    calculations (NumPy). Every plot: a title, axis labels with units and a
    sentence in the notebook that says what the plot shows.

EXAMPLE (reference project – basketball shots)
    grid = court_grid(shots)             NumPy 2-D array of points per shot
    plot_court(grid, figure_path(...))   heat map on a basketball court
    plot_ranking(zone_summary, ...)      bar chart: points per shot by zone
"""

import math
import matplotlib.pyplot as plt


def bar_chart(
    labels,
    values,
    title,
    xlabel,
    ylabel,
    highlight=0,
    path=None,
    value_fmt="{:.1f}",
    figsize=(7, 4),
):
    """Create and optionally save a bar chart with value annotations."""
    colors = ["lightgray"] * len(values)
    if highlight is not None and 0 <= highlight < len(colors):
        colors[highlight] = "tab:red"
    fig, ax = plt.subplots(figsize=figsize)
    bars = ax.bar(labels, values, color=colors)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    if len(values) > 0 and max(values) > 0:
        ax.set_ylim(0, max(values) * 1.12)
    if any(len(line) > 10 for label in labels for line in str(label).splitlines()):
        plt.setp(ax.get_xticklabels(), rotation=20, ha="right")
    for bar, value in zip(bars, values):
        ax.annotate(
            value_fmt.format(value),
            xy=(bar.get_x() + bar.get_width() / 2, bar.get_height()),
            xytext=(0, 3),
            textcoords="offset points",
            ha="center",
            va="bottom",
        )
    if path is not None:
        fig.savefig(path, dpi=150, bbox_inches="tight")
    return fig


def _is_valid_number(value, positive_only=False):
    if value is None:
        return False
    num = float(value)
    if math.isnan(num):
        return False
    if positive_only and num <= 0:
        return False
    return True


def hist_chart(groups, title, xlabel, path=None, bins=20, density=False, log_x=False):
    """Create and optionally save overlapping histograms with shared bins."""
    cleaned = {
        name: [float(v) for v in values if _is_valid_number(v, positive_only=log_x)]
        for name, values in groups.items()
    }
    all_values = [v for vals in cleaned.values() for v in vals]

    bin_edges = bins
    if isinstance(bins, int) and all_values:
        low, high = min(all_values), max(all_values)
        if log_x:
            log_low = math.log10(low)
            log_high = math.log10(high) if high > low else log_low + 1.0
            step = (log_high - log_low) / bins
            bin_edges = [10 ** (log_low + i * step) for i in range(bins + 1)]
        else:
            if high == low:
                high = low + 1.0
            step = (high - low) / bins
            bin_edges = [low + i * step for i in range(bins + 1)]

    fig, ax = plt.subplots(figsize=(7, 4))
    for name, values in cleaned.items():
        if values:
            ax.hist(values, bins=bin_edges, alpha=0.6, density=density, label=name)
    if log_x:
        ax.set_xscale("log")
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Density" if density else "Count")
    ax.legend()
    if path is not None:
        fig.savefig(path, dpi=150, bbox_inches="tight")
    return fig


def scatter_chart(x, y, title, xlabel, ylabel, path=None):
    """Create and optionally save a scatter plot, filtering out missing or NaN pairs."""
    pairs = [
        (float(xv), float(yv))
        for xv, yv in zip(x, y)
        if _is_valid_number(xv) and _is_valid_number(yv)
    ]
    xs = [p[0] for p in pairs]
    ys = [p[1] for p in pairs]
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.scatter(xs, ys, s=10, alpha=0.5)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    if path is not None:
        fig.savefig(path, dpi=150, bbox_inches="tight")
    return fig