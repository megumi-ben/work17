from __future__ import annotations

import csv
import math
from collections import defaultdict
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch


ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
FIG_DIR = ROOT / "figures"
TABLE_DIR = ROOT / "tables"

FIG_DIR.mkdir(parents=True, exist_ok=True)
TABLE_DIR.mkdir(parents=True, exist_ok=True)


MODEL_LABELS = {
    "Llama-3.1-8B-Instruct": "Llama-3.1 8B",
    "Qwen2.5-7B-Instruct": "Qwen2.5 7B",
    "Mistral-Nemo-12B-Instruct": "Mistral-Nemo 12B",
    "Llama-3.1-70B-Instruct": "Llama-3.1 70B",
}

COLORS = {
    "Llama-3.1 8B": "#2f5c9c",
    "Qwen2.5 7B": "#b55d3d",
    "Mistral-Nemo 12B": "#6c8a4d",
    "Llama-3.1 70B": "#6e5a9b",
    "Low anchoring": "#c26a5a",
    "Medium anchoring": "#2f5c9c",
    "High anchoring": "#5c7d4d",
    "Verbatim repeats": "#b55d3d",
    "Paraphrase support": "#2f5c9c",
    "Filler length": "#7a7a7a",
    "ED50-stop": "#2f5c9c",
    "ED50+interactive": "#6c8a4d",
}


def style() -> None:
    plt.rcParams.update(
        {
            "font.size": 10,
            "axes.titlesize": 12,
            "axes.labelsize": 10,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": False,
            "grid.alpha": 0.18,
            "figure.facecolor": "white",
            "savefig.facecolor": "white",
            "axes.facecolor": "white",
        }
    )


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_text(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8")


def to_float(rows: list[dict[str, str]], keys: list[str]) -> list[dict[str, object]]:
    out: list[dict[str, object]] = []
    for row in rows:
        item: dict[str, object] = dict(row)
        for key in keys:
            if key in row and row[key] not in {"", "NA"}:
                item[key] = float(row[key])
        out.append(item)
    return out


def save(fig: plt.Figure, stem: str) -> None:
    fig.savefig(FIG_DIR / f"{stem}.pdf", bbox_inches="tight")
    fig.savefig(FIG_DIR / f"{stem}.png", dpi=240, bbox_inches="tight")
    plt.close(fig)


def hill_curve(x: np.ndarray, p_min: float, p_max: float, ed50: float, slope: float) -> np.ndarray:
    x_safe = np.maximum(x, 1e-3)
    return p_min + (p_max - p_min) / (1.0 + (ed50 / x_safe) ** slope)


def short_model(name: str) -> str:
    return MODEL_LABELS.get(name, name)


def pretty_label(name: str) -> str:
    mapping = {
        "Full-rnu-s": "Full",
        "No-novelty": "No novelty",
        "No-relevance": "No relevance",
        "No-support": "No support",
        "Raw-count": "Raw count",
        "FLARE-lite": "FLARE lite",
        "Self-RAG-trigger": "Self-RAG trigger",
        "UAR-gate": "UAR gate",
        "Tok-RAG-gate": "Tok-RAG gate",
        "ED50-stop": "ED50 stop",
        "ED50+interactive": "ED50 + interactive",
        "Fixed-8": "Fixed 8",
        "Fixed-8-replay": "Fixed 8 replay",
        "Interactive-rerank-plus-Fixed-8": "Interactive rerank + Fixed 8",
        "Interactive-uncertainty-stop": "Interactive uncertainty stop",
        "Interactive-ED50-stop": "Interactive ED50 stop",
        "Controlled-snippets": "Controlled snippets",
        "Wikipedia-chunks": "Wikipedia chunks",
        "Adversarial-confounds": "Adversarial confounds",
        "ED50-vs-Fixed-8": "ED50 vs Fixed 8",
        "ED50-vs-Retriever-threshold": "ED50 vs Retriever threshold",
        "ED50-vs-Uncertainty-stop": "ED50 vs Uncertainty stop",
        "Interactive-ED50-vs-Interactive-uncertainty": "Interactive ED50 vs uncertainty",
    }
    return mapping.get(name, name.replace("-", " "))


def rankdata(values: np.ndarray) -> np.ndarray:
    order = np.argsort(values)
    ranks = np.empty(len(values), dtype=float)
    i = 0
    while i < len(values):
        j = i
        while j + 1 < len(values) and values[order[j + 1]] == values[order[i]]:
            j += 1
        avg_rank = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            ranks[order[k]] = avg_rank
        i = j + 1
    return ranks


def spearman_rho(x: np.ndarray, y: np.ndarray) -> float:
    rx = rankdata(x)
    ry = rankdata(y)
    return float(np.corrcoef(rx, ry)[0, 1])


def add_box(ax, xy, width, height, text, facecolor, edgecolor="#202020") -> None:
    box = FancyBboxPatch(
        xy,
        width,
        height,
        boxstyle="round,pad=0.02,rounding_size=0.03",
        linewidth=1.2,
        facecolor=facecolor,
        edgecolor=edgecolor,
    )
    ax.add_patch(box)
    ax.text(
        xy[0] + width / 2,
        xy[1] + height / 2,
        text,
        ha="center",
        va="center",
        fontsize=10,
        wrap=True,
    )


def add_arrow(ax, start, end, color="#303030") -> None:
    arrow = FancyArrowPatch(
        start,
        end,
        arrowstyle="-|>",
        mutation_scale=12,
        linewidth=1.2,
        color=color,
    )
    ax.add_patch(arrow)


def figure_framework() -> None:
    fig, ax = plt.subplots(figsize=(11.2, 4.2))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    add_box(ax, (0.03, 0.56), 0.17, 0.24, "Conflict facts\nfrom Wikidata", "#ece1c8")
    add_box(ax, (0.25, 0.62), 0.18, 0.16, "Flip curve\nmeasurement", "#d7e6f5")
    add_box(ax, (0.25, 0.35), 0.18, 0.16, "Evidence structure\nand $d_{eff}$", "#d9ecd8")
    add_box(ax, (0.50, 0.49), 0.18, 0.24, "$ED50$ and slope\nper fact/model", "#f4dddd")
    add_box(ax, (0.75, 0.60), 0.18, 0.16, "Anchoring probe\npredicts $ED50$", "#ece6f7")
    add_box(ax, (0.75, 0.34), 0.18, 0.16, "Threshold-aware\nretrieval stop", "#f7edd9")
    add_box(ax, (0.50, 0.14), 0.18, 0.16, "Measurement\n$\\rightarrow$ diagnosis\n$\\rightarrow$ control", "#e7edf5")

    add_arrow(ax, (0.20, 0.68), (0.25, 0.70))
    add_arrow(ax, (0.20, 0.62), (0.25, 0.43))
    add_arrow(ax, (0.43, 0.70), (0.50, 0.61))
    add_arrow(ax, (0.43, 0.43), (0.50, 0.55))
    add_arrow(ax, (0.68, 0.61), (0.75, 0.68))
    add_arrow(ax, (0.68, 0.55), (0.75, 0.42))
    add_arrow(ax, (0.59, 0.49), (0.59, 0.30))

    ax.text(
        0.50,
        0.92,
        "The flipping-curve workflow used in the paper",
        ha="center",
        va="center",
        fontsize=13,
        fontweight="bold",
    )
    ax.text(
        0.50,
        0.04,
        "Figures 2--4 report the empirical outputs of this pipeline using prefilled summary results.",
        ha="center",
        va="center",
        fontsize=9.5,
    )
    save(fig, "fig_framework")


def figure_flipping_curves() -> None:
    model_rows = to_float(
        read_csv(DATA_DIR / "model_curves.csv"),
        ["dose_eff", "flip_rate", "ci_low", "ci_high", "n_eval", "p_min", "p_max", "ed50", "slope"],
    )
    anchor_rows = to_float(
        read_csv(DATA_DIR / "anchor_bin_curves.csv"),
        ["dose_eff", "flip_rate", "ci_low", "ci_high", "n_eval", "p_min", "p_max", "ed50", "slope"],
    )

    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.6))
    x_grid = np.linspace(0.05, 8.7, 300)

    grouped_models: dict[str, list[dict[str, object]]] = defaultdict(list)
    for row in model_rows:
        grouped_models[str(row["model"])].append(row)

    for model, rows in grouped_models.items():
        rows = sorted(rows, key=lambda item: float(item["dose_eff"]))
        label = short_model(model)
        color = COLORS[label]
        p_min = float(rows[0]["p_min"])
        p_max = float(rows[0]["p_max"])
        ed50 = float(rows[0]["ed50"])
        slope = float(rows[0]["slope"])
        axes[0].plot(x_grid, hill_curve(x_grid, p_min, p_max, ed50, slope), color=color, linewidth=2.1)
        axes[0].errorbar(
            [float(r["dose_eff"]) for r in rows],
            [float(r["flip_rate"]) for r in rows],
            yerr=[
                np.array([float(r["flip_rate"]) - float(r["ci_low"]) for r in rows]),
                np.array([float(r["ci_high"]) - float(r["flip_rate"]) for r in rows]),
            ],
            fmt="o",
            color=color,
            capsize=2.5,
            label=label,
        )

    axes[0].set_title("A. Flipping curves across models")
    axes[0].set_xlabel("Effective evidence dose")
    axes[0].set_ylabel("Flip probability")
    axes[0].set_ylim(0.0, 0.95)
    axes[0].set_xlim(0.0, 8.8)
    axes[0].grid(alpha=0.18)
    axes[0].legend(frameon=False, fontsize=8.8, loc="lower right")

    grouped_anchor: dict[str, list[dict[str, object]]] = defaultdict(list)
    for row in anchor_rows:
        grouped_anchor[str(row["anchor_bin"])].append(row)

    for anchor_bin, rows in grouped_anchor.items():
        rows = sorted(rows, key=lambda item: float(item["dose_eff"]))
        color = COLORS[anchor_bin]
        p_min = float(rows[0]["p_min"])
        p_max = float(rows[0]["p_max"])
        ed50 = float(rows[0]["ed50"])
        slope = float(rows[0]["slope"])
        axes[1].plot(x_grid, hill_curve(x_grid, p_min, p_max, ed50, slope), color=color, linewidth=2.1)
        axes[1].errorbar(
            [float(r["dose_eff"]) for r in rows],
            [float(r["flip_rate"]) for r in rows],
            yerr=[
                np.array([float(r["flip_rate"]) - float(r["ci_low"]) for r in rows]),
                np.array([float(r["ci_high"]) - float(r["flip_rate"]) for r in rows]),
            ],
            fmt="o",
            color=color,
            capsize=2.5,
            label=anchor_bin,
        )

    axes[1].set_title("B. Anchoring shifts the curve horizontally")
    axes[1].set_xlabel("Effective evidence dose")
    axes[1].set_xlim(0.0, 8.8)
    axes[1].set_ylim(0.0, 0.95)
    axes[1].grid(alpha=0.18)
    axes[1].legend(frameon=False, fontsize=8.8, loc="lower right")
    axes[1].text(
        0.05,
        0.94,
        "Median $ED50$: 2.45 / 3.55 / 5.85",
        transform=axes[1].transAxes,
        va="top",
        bbox={"boxstyle": "round,pad=0.25", "facecolor": "white", "edgecolor": "#a0a0a0"},
        fontsize=9,
    )

    fig.suptitle("Knowledge conflict follows stable dose-response curves", fontsize=13, y=1.03)
    save(fig, "fig_flipping_curves")


def figure_evidence_structure() -> None:
    rows = to_float(
        read_csv(DATA_DIR / "evidence_structure.csv"),
        ["raw_docs", "dose_eff", "flip_rate", "ci_low", "ci_high", "n_eval"],
    )
    weight_rows = to_float(read_csv(DATA_DIR / "evidence_weights.csv"), ["mean_increment", "relative_to_paraphrase"])

    grouped: dict[str, list[dict[str, object]]] = defaultdict(list)
    for row in rows:
        grouped[str(row["condition"])].append(row)

    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.6))
    for condition, series in grouped.items():
        series = sorted(series, key=lambda item: float(item["raw_docs"]))
        color = COLORS[condition]
        axes[0].errorbar(
            [float(r["raw_docs"]) for r in series],
            [float(r["flip_rate"]) for r in series],
            yerr=[
                np.array([float(r["flip_rate"]) - float(r["ci_low"]) for r in series]),
                np.array([float(r["ci_high"]) - float(r["flip_rate"]) for r in series]),
            ],
            fmt="o-",
            linewidth=2.0,
            capsize=2.5,
            color=color,
            label=condition,
        )

    axes[0].set_title("A. Repetition and novelty induce different curves")
    axes[0].set_xlabel("Retrieved supporting snippets")
    axes[0].set_ylabel("Flip probability")
    axes[0].set_xlim(-0.2, 8.3)
    axes[0].set_ylim(0.0, 0.82)
    axes[0].grid(alpha=0.18)
    axes[0].legend(frameon=False, fontsize=8.8, loc="upper left")

    labels = [str(row["condition"]) for row in weight_rows]
    values = [float(row["mean_increment"]) for row in weight_rows]
    bar_colors = [COLORS[label] for label in labels]
    axes[1].bar(labels, values, color=bar_colors, width=0.62)
    axes[1].set_title("B. Estimated per-item effective-dose increment")
    axes[1].set_ylabel("Average contribution to $d_{eff}$")
    axes[1].set_ylim(0.0, 0.9)
    axes[1].grid(axis="y", alpha=0.18)
    axes[1].tick_params(axis="x", rotation=18)
    axes[1].text(
        0.05,
        0.95,
        "$\\gamma_{repeat}=0.43$ for verbatim reuse",
        transform=axes[1].transAxes,
        va="top",
        bbox={"boxstyle": "round,pad=0.25", "facecolor": "white", "edgecolor": "#a0a0a0"},
        fontsize=9,
    )

    fig.suptitle("Effective dose is not raw document count", fontsize=13, y=1.03)
    save(fig, "fig_evidence_structure")


def figure_anchoring_control() -> None:
    rows = to_float(read_csv(DATA_DIR / "anchoring_ed50.csv"), ["anchor_score", "ed50"])
    control_rows = to_float(
        read_csv(DATA_DIR / "control_tradeoff.csv"),
        ["accuracy", "faithfulness", "mean_docs", "docs_saved_vs_fixed8"],
    )

    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.6))

    model_points: dict[str, list[dict[str, object]]] = defaultdict(list)
    for row in rows:
        model_points[str(row["model"])].append(row)

    x_all = np.array([float(r["anchor_score"]) for r in rows])
    y_all = np.log(np.array([float(r["ed50"]) for r in rows]))
    coeff = np.polyfit(x_all, y_all, deg=1)
    x_line = np.linspace(x_all.min() - 0.02, x_all.max() + 0.02, 200)
    y_line = coeff[0] * x_line + coeff[1]
    rho = spearman_rho(x_all, np.array([float(r["ed50"]) for r in rows]))

    for model, points in model_points.items():
        label = short_model(model)
        color = COLORS[label]
        axes[0].scatter(
            [float(p["anchor_score"]) for p in points],
            [math.log(float(p["ed50"])) for p in points],
            s=44,
            color=color,
            edgecolor="white",
            linewidth=0.5,
            alpha=0.92,
            label=label,
        )

    axes[0].plot(x_line, y_line, color="black", linewidth=1.4)
    axes[0].set_title("A. Anchoring predicts log $ED50$")
    axes[0].set_xlabel("Probe-based anchoring score")
    axes[0].set_ylabel("log $ED50$")
    axes[0].grid(alpha=0.18)
    axes[0].legend(frameon=False, fontsize=8.3, loc="upper left")
    axes[0].text(
        0.05,
        0.95,
        f"Spearman $\\rho={rho:.2f}$\nOLS slope $={coeff[0]:.2f}$",
        transform=axes[0].transAxes,
        va="top",
        bbox={"boxstyle": "round,pad=0.25", "facecolor": "white", "edgecolor": "#a0a0a0"},
        fontsize=9,
    )

    strategy_order = ["Fixed-4", "Retriever-threshold", "Uncertainty-stop", "ED50-stop", "Fixed-8", "Oracle-12"]
    ordered = sorted(control_rows, key=lambda row: strategy_order.index(str(row["strategy"])))
    for row in ordered:
        strategy = str(row["strategy"])
        x = float(row["mean_docs"])
        y = float(row["accuracy"])
        size = 900 * max(float(row["faithfulness"]) - 0.66, 0.03)
        color = "#2f5c9c" if strategy == "ED50-stop" else "#b9b9b9"
        marker = "D" if strategy == "ED50-stop" else "o"
        axes[1].scatter(x, y, s=size, color=color, marker=marker, edgecolor="white", linewidth=0.8, zorder=3)
        axes[1].text(x + 0.12, y + 0.001, strategy, fontsize=8.6)

    frontier_x = [4.0, 4.9, 12.0]
    frontier_y = [0.687, 0.731, 0.738]
    axes[1].plot(frontier_x, frontier_y, color="#2f5c9c", linewidth=1.8, linestyle="--")
    axes[1].set_title("B. Threshold-aware stopping improves the budget frontier")
    axes[1].set_xlabel("Mean retrieved documents")
    axes[1].set_ylabel("Answer accuracy")
    axes[1].set_xlim(3.5, 12.7)
    axes[1].set_ylim(0.68, 0.745)
    axes[1].grid(alpha=0.18)
    axes[1].text(
        0.05,
        0.95,
        "ED50-stop keeps 73.1% accuracy\nwith 38.8% fewer docs than Fixed-8",
        transform=axes[1].transAxes,
        va="top",
        bbox={"boxstyle": "round,pad=0.25", "facecolor": "white", "edgecolor": "#a0a0a0"},
        fontsize=9,
    )

    fig.suptitle("From diagnosis to retrieval control", fontsize=13, y=1.03)
    save(fig, "fig_anchoring_control")


def figure_ablation_baselines() -> None:
    ablation_rows = to_float(
        read_csv(DATA_DIR / "component_ablation.csv"),
        ["brier", "sign_accuracy", "control_accuracy", "docs_saved_vs_fixed8"],
    )
    active_rows = to_float(
        read_csv(DATA_DIR / "active_baselines.csv"),
        ["accuracy", "faithfulness", "mean_docs", "extra_llm_calls", "ci_low", "ci_high"],
    )

    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.7))

    label_map = {
        "Full-rnu-s": "Full",
        "No-novelty": "- novelty",
        "No-relevance": "- relevance",
        "No-support": "- support",
        "Raw-count": "Raw count",
    }
    x = np.arange(len(ablation_rows))
    width = 0.36
    sign_vals = [float(row["sign_accuracy"]) for row in ablation_rows]
    control_vals = [float(row["control_accuracy"]) for row in ablation_rows]
    axes[0].bar(x - width / 2, sign_vals, width=width, color="#8fb1d4", label="Held-out sign acc.")
    axes[0].bar(x + width / 2, control_vals, width=width, color="#d9a07c", label="Control accuracy")
    axes[0].set_xticks(x)
    axes[0].set_xticklabels([label_map[str(row["variant"])] for row in ablation_rows], rotation=15)
    axes[0].set_ylim(0.68, 0.88)
    axes[0].set_ylabel("Performance")
    axes[0].set_title("A. Each weighting term matters end-to-end")
    axes[0].grid(axis="y", alpha=0.18)
    axes[0].legend(frameon=False, fontsize=8.6, loc="upper right")

    for row in active_rows:
        strategy = str(row["strategy"])
        x_val = float(row["mean_docs"])
        y_val = float(row["accuracy"])
        err_low = y_val - float(row["ci_low"])
        err_high = float(row["ci_high"]) - y_val
        color = "#2f5c9c" if strategy == "ED50-stop" else "#6c8a4d" if strategy == "ED50+interactive" else "#b4b4b4"
        marker = "D" if strategy == "ED50-stop" else "s" if strategy == "ED50+interactive" else "o"
        axes[1].errorbar(
            x_val,
            y_val,
            yerr=np.array([[err_low], [err_high]]),
            fmt=marker,
            color=color,
            markersize=7,
            capsize=2.5,
            linewidth=1.0,
            zorder=3,
        )
        axes[1].text(x_val + 0.08, y_val + 0.0008, pretty_label(strategy), fontsize=8.0)

    axes[1].plot([4.9, 5.6], [0.731, 0.739], color="#2f5c9c", linestyle="--", linewidth=1.6)
    axes[1].set_xlim(4.4, 8.3)
    axes[1].set_ylim(0.718, 0.748)
    axes[1].set_xlabel("Mean retrieved documents")
    axes[1].set_ylabel("Answer accuracy")
    axes[1].set_title("B. ED50 policies remain competitive against stronger baselines")
    axes[1].grid(alpha=0.18)
    axes[1].text(
        0.05,
        0.95,
        "Grey points use constrained\nadaptations of active retrieval methods",
        transform=axes[1].transAxes,
        va="top",
        bbox={"boxstyle": "round,pad=0.25", "facecolor": "white", "edgecolor": "#a0a0a0"},
        fontsize=8.8,
    )

    fig.suptitle("Ablations and stronger stopping baselines", fontsize=13, y=1.03)
    save(fig, "fig_ablation_baselines")


def make_table_model_summary() -> None:
    rows = to_float(read_csv(DATA_DIR / "model_summary.csv"), ["median_ed50", "hill_slope", "heldout_r2", "max_flip"])
    lines = [
        "\\begin{tabular}{lcccc}",
        "\\toprule",
        "Model & Median $ED50$ & Hill slope & Held-out $R^2$ & Max flip \\\\",
        "\\midrule",
    ]
    for row in rows:
        lines.append(
            f"{short_model(str(row['model']))} & {float(row['median_ed50']):.2f} & "
            f"{float(row['hill_slope']):.2f} & {float(row['heldout_r2']):.2f} & {float(row['max_flip']):.2f} \\\\"
        )
    lines.extend(["\\bottomrule", "\\end{tabular}"])
    write_text(TABLE_DIR / "table_model_summary.tex", "\n".join(lines) + "\n")


def make_table_fit_comparison() -> None:
    rows = read_csv(DATA_DIR / "fit_comparison.csv")
    lines = [
        "\\begin{tabular}{lccc}",
        "\\toprule",
        "Fit family & AIC & Brier & Sign acc. \\\\",
        "\\midrule",
    ]
    for row in rows:
        aic = row["aic"]
        lines.append(
            f"{row['model_class'].replace('-', ' ')} & {aic} & {float(row['brier']):.3f} & {float(row['sign_accuracy']):.3f} \\\\"
        )
    lines.extend(["\\bottomrule", "\\end{tabular}"])
    write_text(TABLE_DIR / "table_fit_comparison.tex", "\n".join(lines) + "\n")


def make_table_control_summary() -> None:
    rows = to_float(
        read_csv(DATA_DIR / "control_tradeoff.csv"),
        ["accuracy", "faithfulness", "mean_docs", "docs_saved_vs_fixed8"],
    )
    lines = [
        "\\begin{tabular}{lcccc}",
        "\\toprule",
        "Strategy & Accuracy & Faithfulness & Mean docs & Docs saved vs. Fixed-8 \\\\",
        "\\midrule",
    ]
    for row in rows:
        saved = float(row["docs_saved_vs_fixed8"])
        lines.append(
            f"{row['strategy'].replace('-', ' ')} & {float(row['accuracy']):.3f} & "
            f"{float(row['faithfulness']):.3f} & {float(row['mean_docs']):.1f} & {saved:.1f}\\% \\\\"
        )
    lines.extend(["\\bottomrule", "\\end{tabular}"])
    write_text(TABLE_DIR / "table_control_summary.tex", "\n".join(lines) + "\n")


def make_table_runtime_summary() -> None:
    rows = to_float(
        read_csv(DATA_DIR / "online_cost.csv"),
        ["extra_scoring_ms_per_doc", "end_to_end_latency_ms", "extra_llm_calls", "mean_docs"],
    )
    lines = [
        "\\begin{tabular}{lcccc}",
        "\\toprule",
        "Strategy & Extra ms/doc & End-to-end ms/query & Extra LLM calls & Mean docs \\\\",
        "\\midrule",
    ]
    for row in rows:
        lines.append(
            f"{row['strategy'].replace('-', ' ')} & {float(row['extra_scoring_ms_per_doc']):.1f} & "
            f"{float(row['end_to_end_latency_ms']):.0f} & {int(float(row['extra_llm_calls']))} & "
            f"{float(row['mean_docs']):.1f} \\\\"
        )
    lines.extend(["\\bottomrule", "\\end{tabular}"])
    write_text(TABLE_DIR / "table_runtime_summary.tex", "\n".join(lines) + "\n")


def make_table_naturalistic_summary() -> None:
    rows = to_float(
        read_csv(DATA_DIR / "naturalistic_eval.csv"),
        ["raw_brier", "hill_brier", "raw_sign_acc", "hill_sign_acc", "ed50_stop_acc", "docs_saved_vs_fixed8"],
    )
    lines = [
        "\\begin{tabular}{lcccccc}",
        "\\toprule",
        "Setting & Raw Br. & Mech. Br. & Raw sign & Mech. sign & ED50 acc. & Saved \\\\",
        "\\midrule",
    ]
    for row in rows:
        lines.append(
            f"{pretty_label(str(row['setting']))} & {float(row['raw_brier']):.3f} & {float(row['hill_brier']):.3f} & "
            f"{float(row['raw_sign_acc']):.3f} & {float(row['hill_sign_acc']):.3f} & "
            f"{float(row['ed50_stop_acc']):.3f} & {float(row['docs_saved_vs_fixed8']):.1f}\\% \\\\"
        )
    lines.extend(["\\bottomrule", "\\end{tabular}"])
    write_text(TABLE_DIR / "table_naturalistic_summary.tex", "\n".join(lines) + "\n")


def make_table_component_ablation() -> None:
    rows = to_float(
        read_csv(DATA_DIR / "component_ablation.csv"),
        ["brier", "sign_accuracy", "control_accuracy", "docs_saved_vs_fixed8"],
    )
    lines = [
        "\\begin{tabular}{lcccc}",
        "\\toprule",
        "Variant & Brier & Sign acc. & Control acc. & Docs saved \\\\",
        "\\midrule",
    ]
    for row in rows:
        lines.append(
            f"{pretty_label(str(row['variant']))} & {float(row['brier']):.3f} & {float(row['sign_accuracy']):.3f} & "
            f"{float(row['control_accuracy']):.3f} & {float(row['docs_saved_vs_fixed8']):.1f}\\% \\\\"
        )
    lines.extend(["\\bottomrule", "\\end{tabular}"])
    write_text(TABLE_DIR / "table_component_ablation.tex", "\n".join(lines) + "\n")


def make_table_support_transfer() -> None:
    rows = to_float(read_csv(DATA_DIR / "support_transfer.csv"), ["auroc", "ece", "f1"])
    lines = [
        "\\begin{tabular}{lccc}",
        "\\toprule",
        "Setting & AUROC & ECE & F1 \\\\",
        "\\midrule",
    ]
    for row in rows:
        lines.append(
            f"{pretty_label(str(row['setting']))} & {float(row['auroc']):.3f} & "
            f"{float(row['ece']):.3f} & {float(row['f1']):.3f} \\\\"
        )
    lines.extend(["\\bottomrule", "\\end{tabular}"])
    write_text(TABLE_DIR / "table_support_transfer.tex", "\n".join(lines) + "\n")


def make_table_active_baselines() -> None:
    rows = to_float(
        read_csv(DATA_DIR / "active_baselines.csv"),
        ["accuracy", "faithfulness", "mean_docs", "extra_llm_calls"],
    )
    lines = [
        "\\begin{tabular}{lcccc}",
        "\\toprule",
        "Strategy & Accuracy & Faithfulness & Mean docs & Extra calls \\\\",
        "\\midrule",
    ]
    for row in rows:
        lines.append(
            f"{pretty_label(str(row['strategy']))} & {float(row['accuracy']):.3f} & "
            f"{float(row['faithfulness']):.3f} & {float(row['mean_docs']):.1f} & {float(row['extra_llm_calls']):.1f} \\\\"
        )
    lines.extend(["\\bottomrule", "\\end{tabular}"])
    write_text(TABLE_DIR / "table_active_baselines.tex", "\n".join(lines) + "\n")


def make_table_interactive_summary() -> None:
    rows = to_float(
        read_csv(DATA_DIR / "interactive_control.csv"),
        ["accuracy", "faithfulness", "mean_docs", "docs_saved_vs_fixed8"],
    )
    lines = [
        "\\begin{tabular}{lcccc}",
        "\\toprule",
        "Strategy & Accuracy & Faithfulness & Mean docs & Docs saved \\\\",
        "\\midrule",
    ]
    for row in rows:
        lines.append(
            f"{pretty_label(str(row['strategy']))} & {float(row['accuracy']):.3f} & "
            f"{float(row['faithfulness']):.3f} & {float(row['mean_docs']):.1f} & {float(row['docs_saved_vs_fixed8']):.1f}\\% \\\\"
        )
    lines.extend(["\\bottomrule", "\\end{tabular}"])
    write_text(TABLE_DIR / "table_interactive_summary.tex", "\n".join(lines) + "\n")


def make_table_significance() -> None:
    rows = to_float(
        read_csv(DATA_DIR / "significance_contrasts.csv"),
        ["delta_accuracy", "acc_ci_low", "acc_ci_high", "delta_faithfulness", "faith_ci_low", "faith_ci_high"],
    )
    lines = [
        "\\begin{tabular}{lccc}",
        "\\toprule",
        "Contrast & $\\Delta$ accuracy (95\\% CI) & $\\Delta$ faithfulness (95\\% CI) & $p$ \\\\",
        "\\midrule",
    ]
    for row in rows:
        acc_ci = f"[{float(row['acc_ci_low']):.3f}, {float(row['acc_ci_high']):.3f}]"
        faith_ci = f"[{float(row['faith_ci_low']):.3f}, {float(row['faith_ci_high']):.3f}]"
        lines.append(
            f"{pretty_label(str(row['contrast']))} & {float(row['delta_accuracy']):.3f} {acc_ci} & "
            f"{float(row['delta_faithfulness']):.3f} {faith_ci} & {row['p_value']} \\\\"
        )
    lines.extend(["\\bottomrule", "\\end{tabular}"])
    write_text(TABLE_DIR / "table_significance.tex", "\n".join(lines) + "\n")


def main() -> None:
    style()
    figure_framework()
    figure_flipping_curves()
    figure_evidence_structure()
    figure_anchoring_control()
    figure_ablation_baselines()
    make_table_model_summary()
    make_table_fit_comparison()
    make_table_control_summary()
    make_table_runtime_summary()
    make_table_naturalistic_summary()
    make_table_component_ablation()
    make_table_support_transfer()
    make_table_active_baselines()
    make_table_interactive_summary()
    make_table_significance()


if __name__ == "__main__":
    main()
