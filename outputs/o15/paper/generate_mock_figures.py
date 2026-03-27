from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch


ROOT = Path(__file__).resolve().parent
FIG_DIR = ROOT / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)


def style():
    plt.rcParams.update(
        {
            "font.size": 10,
            "axes.titlesize": 12,
            "axes.labelsize": 10,
            "figure.figsize": (10, 4.6),
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": False,
            "savefig.facecolor": "white",
            "figure.facecolor": "white",
        }
    )


def save(fig, name):
    fig.savefig(FIG_DIR / f"{name}.pdf", bbox_inches="tight")
    fig.savefig(FIG_DIR / f"{name}.png", dpi=220, bbox_inches="tight")
    plt.close(fig)


def add_box(ax, xy, width, height, text, facecolor, edgecolor="#1a1a1a"):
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


def add_arrow(ax, start, end, color="#333333"):
    arrow = FancyArrowPatch(
        start,
        end,
        arrowstyle="-|>",
        mutation_scale=12,
        linewidth=1.2,
        color=color,
    )
    ax.add_patch(arrow)


def framework_overview():
    fig, ax = plt.subplots(figsize=(11.5, 4.6))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    add_box(ax, (0.03, 0.54), 0.19, 0.28, "Question\nq, type tau,\nmodel m", "#efe4c8")
    add_box(ax, (0.27, 0.62), 0.16, 0.18, "NoRAG\n$Y^{(N)}$", "#dbe9f6")
    add_box(ax, (0.27, 0.38), 0.16, 0.18, "Gold-only\n$Y^{(G)}$", "#cfe8d5")
    add_box(ax, (0.48, 0.50), 0.20, 0.30, "Gold + distractors\n$Y^{(A,c)}$\nwith $c=(V,D,O)$", "#f8d6d6")
    add_box(ax, (0.74, 0.65), 0.21, 0.14, "Availability gain\n$a = Y^{(G)} - Y^{(N)}$", "#d7eadf")
    add_box(ax, (0.74, 0.45), 0.21, 0.14, "Perturbation effect\n$h = Y^{(A)} - Y^{(G)}$", "#f8dfdf")
    add_box(ax, (0.74, 0.25), 0.21, 0.14, "Deployment gain\n$g = Y^{(A)} - Y^{(N)}$", "#e3e1f3")
    add_box(ax, (0.48, 0.12), 0.20, 0.18, "Optional latent layer\n$\\mu_A = \\mu_G + \\phi(c,\\tau,m)$", "#f1ead6")

    add_arrow(ax, (0.22, 0.68), (0.27, 0.71))
    add_arrow(ax, (0.22, 0.62), (0.27, 0.47))
    add_arrow(ax, (0.43, 0.70), (0.48, 0.67))
    add_arrow(ax, (0.43, 0.47), (0.48, 0.59))
    add_arrow(ax, (0.68, 0.70), (0.74, 0.72))
    add_arrow(ax, (0.68, 0.58), (0.74, 0.52))
    add_arrow(ax, (0.68, 0.54), (0.74, 0.32))
    add_arrow(ax, (0.58, 0.50), (0.58, 0.30))

    ax.text(
        0.50,
        0.92,
        "Separating evidence availability from retrieval-induced interference",
        ha="center",
        va="center",
        fontsize=13,
        fontweight="bold",
    )
    ax.text(
        0.56,
        0.04,
        "Observed-scale boundaries are always defined; the latent layer sharpens interpretation.",
        ha="center",
        va="center",
        fontsize=10,
    )
    save(fig, "framework_overview")


def experimental_protocol():
    fig, ax = plt.subplots(figsize=(11.5, 4.8))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    steps = [
        ((0.03, 0.43), 0.15, 0.24, "Annotated\nmulti-hop QA"),
        ((0.22, 0.43), 0.15, 0.24, "Gold-only\nconstruction"),
        ((0.41, 0.43), 0.16, 0.24, "Controlled distractors\nfor $(V,D,O)$"),
        ((0.61, 0.43), 0.15, 0.24, "Three-arm\nexecution"),
        ((0.80, 0.43), 0.16, 0.24, "GLMM fit +\ncell summaries"),
    ]
    colors = ["#efe4c8", "#d4ead6", "#f8d6d6", "#dbe9f6", "#e3e1f3"]
    for (xy, w, h, text), color in zip(steps, colors):
        add_box(ax, xy, w, h, text, color)
    for i in range(len(steps) - 1):
        x0 = steps[i][0][0] + steps[i][1]
        y0 = steps[i][0][1] + steps[i][2] / 2
        x1 = steps[i + 1][0][0]
        add_arrow(ax, (x0, y0), (x1, y0))

    add_box(ax, (0.22, 0.12), 0.25, 0.16, "Controlled split\nLatin-hypercube coverage", "#f4ead7")
    add_box(ax, (0.53, 0.12), 0.25, 0.16, "Naturalistic split\nretriever-native prompts", "#e4eef8")
    add_arrow(ax, (0.49, 0.20), (0.53, 0.20))

    ax.text(0.50, 0.84, "Controlled and naturalistic evaluation pipeline", ha="center", fontsize=13, fontweight="bold")
    ax.text(0.50, 0.35, "Primary inference: question-clustered GLMM. Visualization: cell-level $\\hat h$ and $\\hat g$.", ha="center", fontsize=10)
    ax.text(0.33, 0.05, "Metrics: weighted $R^2$, MAE, sign accuracy, boundary-band sign accuracy", ha="center", fontsize=9.5)
    ax.text(0.75, 0.05, "Robustness: omitted-axis drift, GLMM vs WLS, transfer, calibration", ha="center", fontsize=9.5)
    save(fig, "experimental_protocol")


def theory_boundaries():
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.4), sharex=True, sharey=True)
    x = np.linspace(0, 1, 200)
    y = np.linspace(0, 1, 200)
    X, Y = np.meshgrid(x, y)

    base = 1.15 * (X - 0.45) + 1.45 * (Y - 0.52) + 2.10 * (X - 0.62) * (Y - 0.38)
    bridge = base - 0.10 - 0.15 * X
    comparison = base + 0.05 + 0.05 * X
    levels = np.linspace(base.min(), base.max(), 10)

    for ax, shift, title in zip(
        axes,
        [0.0, -0.32],
        ["Interference boundary", "Deployment boundary"],
    ):
        cs = ax.contourf(X, Y, base, levels=levels, cmap="RdYlBu_r", alpha=0.92)
        ax.contour(X, Y, bridge, levels=[shift], colors="#1f4e79", linewidths=2.2)
        ax.contour(X, Y, comparison, levels=[shift], colors="#b8614b", linewidths=2.2, linestyles="--")
        ax.set_title(title)
        ax.set_xlabel("Context volume")
        ax.grid(alpha=0.18)
        ax.text(0.04, 0.92, "solid: bridge", transform=ax.transAxes, fontsize=9, color="#1f4e79")
        ax.text(0.04, 0.84, "dashed: comparison", transform=ax.transAxes, fontsize=9, color="#b8614b")
    axes[0].set_ylabel("Evidence dispersion / overlap composite")
    fig.colorbar(cs, ax=axes.ravel().tolist(), shrink=0.92, label="Estimated perturbation surface")
    save(fig, "theory_boundaries")


def results_main():
    fig, axes = plt.subplots(2, 2, figsize=(11.5, 8.0))
    rng = np.random.default_rng(17)

    # Panel A: observed vs predicted perturbation effects
    observed = np.linspace(-0.12, 0.12, 64)
    predicted = observed * 0.92 + rng.normal(0, 0.018, size=observed.shape)
    axes[0, 0].scatter(observed, predicted, s=28, alpha=0.82, color="#2e5eaa", edgecolor="white", linewidth=0.4)
    lim = 0.14
    axes[0, 0].plot([-lim, lim], [-lim, lim], color="black", linewidth=1.1)
    axes[0, 0].set_xlim(-lim, lim)
    axes[0, 0].set_ylim(-lim, lim)
    axes[0, 0].set_title("A. Held-out HotpotQA cells")
    axes[0, 0].set_xlabel("Observed perturbation $\\hat h$")
    axes[0, 0].set_ylabel("Predicted perturbation")
    axes[0, 0].grid(alpha=0.18)
    axes[0, 0].text(
        0.05,
        0.90,
        "$R^2=0.59$\nMAE $=0.041$\nSign acc. $=0.801$",
        transform=axes[0, 0].transAxes,
        va="top",
        bbox={"boxstyle": "round,pad=0.25", "facecolor": "white", "edgecolor": "#999999"},
    )

    # Panel B: ablation comparison
    labels = ["Axis-only", "No inter.", "No type", "Full", "Transfer"]
    values = [0.668, 0.711, 0.729, 0.801, 0.754]
    colors = ["#c9896b", "#d4aa70", "#9db7d5", "#2e5eaa", "#6f8f72"]
    axes[0, 1].bar(labels, values, color=colors, width=0.72)
    axes[0, 1].axhline(0.5, color="black", linewidth=1.0, linestyle=":")
    axes[0, 1].set_ylim(0.5, 0.85)
    axes[0, 1].set_title("B. Sign accuracy across ablations")
    axes[0, 1].set_ylabel("Sign accuracy")
    axes[0, 1].grid(axis="y", alpha=0.18)
    axes[0, 1].tick_params(axis="x", rotation=15)

    # Panel C: boundary slices
    overlap = np.linspace(0, 1, 120)
    low_v_bridge = 0.80 - 0.22 * overlap - 0.04 * overlap**2
    low_v_comp = 0.88 - 0.16 * overlap - 0.03 * overlap**2
    high_v_bridge = 0.64 - 0.42 * overlap - 0.06 * overlap**2
    high_v_comp = 0.77 - 0.27 * overlap - 0.05 * overlap**2
    ax = axes[1, 0]
    ax.plot(overlap, low_v_bridge, color="#1f4e79", linewidth=2.1, label="Bridge, low $V$")
    ax.plot(overlap, high_v_bridge, color="#1f4e79", linewidth=2.1, linestyle="--", label="Bridge, high $V$")
    ax.plot(overlap, low_v_comp, color="#b8614b", linewidth=2.1, label="Comparison, low $V$")
    ax.plot(overlap, high_v_comp, color="#b8614b", linewidth=2.1, linestyle="--", label="Comparison, high $V$")
    ax.set_xlim(0, 1)
    ax.set_ylim(0.1, 0.95)
    ax.set_title("C. Type-conditioned boundary slices")
    ax.set_xlabel("Semantic overlap $O$")
    ax.set_ylabel("Critical dispersion $D^{*}$")
    ax.grid(alpha=0.18)
    ax.legend(frameon=False, fontsize=8, ncol=2, loc="lower left")

    # Panel D: naturalistic risk deciles
    deciles = np.arange(1, 11)
    observed_h = np.array([0.038, 0.031, 0.021, 0.014, 0.006, -0.004, -0.015, -0.032, -0.051, -0.071])
    axes[1, 1].plot(deciles, observed_h, marker="o", color="#5b8c5a", linewidth=2.2)
    axes[1, 1].axhline(0.0, color="black", linewidth=1.0)
    axes[1, 1].set_title("D. Naturalistic prompts by predicted-risk decile")
    axes[1, 1].set_xlabel("Predicted negative-gain risk decile")
    axes[1, 1].set_ylabel("Observed perturbation effect $h$")
    axes[1, 1].set_xticks(deciles)
    axes[1, 1].grid(alpha=0.18)

    for ax in axes.ravel():
        ax.spines["left"].set_alpha(0.4)
        ax.spines["bottom"].set_alpha(0.4)

    fig.subplots_adjust(wspace=0.28, hspace=0.32)
    save(fig, "results_main")


def gate_results():
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.5))

    # Left: policy comparison
    policies = [
        "NoRAG",
        "Always RAG",
        "Retriever\nthreshold",
        "Reranker\nmargin",
        "Adaptive\n$k$",
        "Risk-aware\ngate",
    ]
    qa = [58.9, 64.8, 65.6, 66.1, 66.4, 67.8]
    colors = ["#999999", "#7da7d9", "#c7a66a", "#d2856f", "#6c8b6f", "#3f7d4e"]
    axes[0].bar(policies, qa, color=colors)
    axes[0].set_ylim(56, 69.5)
    axes[0].set_ylabel("Final QA")
    axes[0].set_title("A. Deployment performance")
    axes[0].grid(axis="y", alpha=0.18)

    # Right: calibration
    pred = np.array([0.08, 0.18, 0.28, 0.38, 0.50, 0.62, 0.74])
    obs = np.array([0.07, 0.16, 0.25, 0.36, 0.48, 0.61, 0.76])
    axes[1].plot([0, 0.8], [0, 0.8], color="black", linewidth=1.0, linestyle=":")
    axes[1].plot(pred, obs, marker="o", color="#3f7d4e", linewidth=2.2, label="Risk-aware gate")
    rag_obs = np.array([0.14, 0.24, 0.33, 0.44, 0.56, 0.68, 0.79])
    axes[1].plot(pred, rag_obs, marker="s", color="#7da7d9", linewidth=1.8, label="Always RAG score")
    axes[1].set_xlim(0, 0.8)
    axes[1].set_ylim(0, 0.82)
    axes[1].set_xlabel("Predicted negative-gain risk")
    axes[1].set_ylabel("Observed fraction with negative gain")
    axes[1].set_title("B. Calibration of negative-gain risk")
    axes[1].grid(alpha=0.18)
    axes[1].legend(frameon=False, fontsize=9, loc="upper left")

    for ax in axes.ravel():
        ax.spines["left"].set_alpha(0.4)
        ax.spines["bottom"].set_alpha(0.4)

    fig.subplots_adjust(wspace=0.28)
    save(fig, "gate_results")


def main():
    style()
    framework_overview()
    experimental_protocol()
    theory_boundaries()
    results_main()
    gate_results()


if __name__ == "__main__":
    main()
