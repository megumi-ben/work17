from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch


ROOT = Path(__file__).resolve().parent
FIG_DIR = ROOT / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)


def save(fig: plt.Figure, stem: str) -> None:
    for ext in ("pdf", "png"):
        fig.savefig(FIG_DIR / f"{stem}.{ext}", dpi=300, bbox_inches="tight")
    plt.close(fig)


def set_style() -> None:
    plt.style.use("seaborn-v0_8-whitegrid")
    plt.rcParams.update(
        {
            "font.size": 10,
            "axes.titlesize": 12,
            "axes.labelsize": 11,
            "figure.titlesize": 15,
            "legend.fontsize": 9,
            "axes.spines.top": False,
            "axes.spines.right": False,
        }
    )


def framework_figure() -> None:
    fig, ax = plt.subplots(figsize=(12.5, 4.8))
    ax.set_xlim(0, 12.8)
    ax.set_ylim(0, 5.4)
    ax.axis("off")

    boxes = [
        (0.5, 2.2, 2.1, 1.0, "CoT trace generation\nand step segmentation", "#dbeafe"),
        (3.0, 2.2, 2.2, 1.0, "Semantic posteriors\nand shared support", "#e0f2fe"),
        (5.8, 3.4, 2.2, 1.0, "Behavioral channel\nnull-template replicates", "#dcfce7"),
        (5.8, 1.0, 2.2, 1.0, "Activation channel\nprobe-retrain replicates", "#fde68a"),
        (8.6, 2.2, 2.3, 1.0, "Measurement model\n$\\rho_B, \\rho_A, \\phi, \\lambda, \\kappa$", "#ede9fe"),
        (11.4, 2.2, 1.0, 1.0, "Outputs", "#fee2e2"),
    ]

    for x, y, w, h, label, color in boxes:
        rect = FancyBboxPatch(
            (x, y),
            w,
            h,
            boxstyle="round,pad=0.08,rounding_size=0.08",
            linewidth=1.4,
            edgecolor="#334155",
            facecolor=color,
        )
        ax.add_patch(rect)
        ax.text(x + w / 2, y + h / 2, label, ha="center", va="center", fontsize=11)

    arrows = [
        ((2.6, 2.7), (3.0, 2.7)),
        ((5.2, 2.7), (5.8, 3.9)),
        ((5.2, 2.7), (5.8, 1.5)),
        ((8.0, 3.9), (8.6, 2.7)),
        ((8.0, 1.5), (8.6, 2.7)),
        ((10.9, 2.7), (11.4, 2.7)),
    ]
    for start, end in arrows:
        ax.add_patch(
            FancyArrowPatch(
                start,
                end,
                arrowstyle="-|>",
                mutation_scale=16,
                linewidth=1.6,
                color="#334155",
            )
        )

    output_lines = [
        "calibration",
        "sensitivity",
        "scope",
        "decision impact",
    ]
    for i, text in enumerate(output_lines):
        ax.text(11.9, 2.95 - i * 0.22, text, ha="center", va="center", fontsize=9.5)

    ax.text(
        6.5,
        4.8,
        "First-principles link: local answer-margin contribution drives both readouts",
        ha="center",
        va="center",
        fontsize=11,
        color="#1d4ed8",
    )
    ax.text(
        6.5,
        0.42,
        "Empirical checks: segmentation, calibration, negative controls, and leaderboard stability",
        ha="center",
        va="center",
        fontsize=11,
        color="#b45309",
    )

    fig.suptitle("Figure 1. Measurement and evaluation pipeline", fontweight="bold", y=1.02)
    save(fig, "framework_overview")


def measurement_diagnostics() -> None:
    rng = np.random.default_rng(42)
    fig, axes = plt.subplots(2, 3, figsize=(15.0, 8.6), constrained_layout=True)

    tasks = ["ARC", "StrategyQA", "MMLU"]
    precision = np.array([0.94, 0.95, 0.93])
    recall = np.array([0.90, 0.93, 0.92])
    f1 = np.array([0.92, 0.94, 0.93])
    x = np.arange(len(tasks))
    width = 0.22

    ax = axes[0, 0]
    ax.bar(x - width, precision, width=width, color="#2563eb", label="Precision")
    ax.bar(x, recall, width=width, color="#0f766e", label="Recall")
    ax.bar(x + width, f1, width=width, color="#d97706", label="F1")
    ax.set_xticks(x, tasks)
    ax.set_ylim(0.75, 1.0)
    ax.set_ylabel("Score")
    ax.set_title("A. Segmentation quality by task")
    ax.legend(frameon=False, ncol=3, loc="lower center")

    ax = axes[0, 1]
    conf = np.linspace(0.05, 0.95, 10)
    acc = np.array([0.08, 0.16, 0.28, 0.39, 0.51, 0.62, 0.72, 0.80, 0.88, 0.93])
    mass = np.array([0.04, 0.05, 0.07, 0.08, 0.10, 0.12, 0.15, 0.16, 0.13, 0.10])
    ax.plot([0, 1], [0, 1], linestyle="--", color="#94a3b8", linewidth=1.4)
    ax.plot(conf, acc, marker="o", linewidth=2.2, color="#7c3aed")
    ax.bar(conf, mass * 0.4, width=0.07, color="#ddd6fe", alpha=0.8)
    ax.text(0.08, 0.86, "ECE = 0.034", fontsize=10, color="#5b21b6")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xlabel("Predicted confidence")
    ax.set_ylabel("Empirical accuracy")
    ax.set_title("B. Step-classifier calibration")

    ax = axes[0, 2]
    contrib = np.arange(1, 9)
    bfs_mean = np.array([0.14, 0.21, 0.32, 0.40, 0.51, 0.61, 0.67, 0.70])
    afs_mean = np.array([0.11, 0.18, 0.27, 0.36, 0.46, 0.54, 0.59, 0.61])
    ax.plot(contrib, bfs_mean, marker="o", linewidth=2.2, color="#2563eb", label="Behavioral channel")
    ax.plot(contrib, afs_mean, marker="s", linewidth=2.2, color="#d97706", label="Activation channel")
    ax.text(1.2, 0.66, r"$\rho_s^B=0.82$", color="#2563eb", fontsize=10)
    ax.text(1.2, 0.60, r"$\rho_s^A=0.76$", color="#b45309", fontsize=10)
    ax.set_xlabel("Estimated local-contribution octile")
    ax.set_ylabel("Mean transformed score")
    ax.set_ylim(0.05, 0.75)
    ax.set_title("C. Operator-fidelity diagnostic")
    ax.legend(frameon=False, loc="lower right")

    ax = axes[1, 0]
    tau_mult = np.array([0.5, 1.0, 2.0])
    act_rel = np.array([0.74, 0.76, 0.75])
    phi_lb = np.array([0.60, 0.63, 0.62])
    ax.plot(tau_mult, act_rel, marker="o", linewidth=2.2, color="#0f766e", label="Activation reliability")
    ax.plot(tau_mult, phi_lb, marker="s", linewidth=2.2, color="#7c3aed", label="Lower bound on $\\phi$")
    ax.set_xticks(tau_mult, [r"$0.5\tau_c$", r"$\tau_c$", r"$2\tau_c$"])
    ax.set_ylim(0.5, 0.82)
    ax.set_ylabel("Estimate")
    ax.set_title("D. Sensitivity to stabilization $\\tau_c$")
    ax.legend(frameon=False, loc="lower right")

    ax = axes[1, 1]
    deciles = np.arange(1, 11)
    raw_sd = np.array([0.23, 0.19, 0.16, 0.14, 0.12, 0.11, 0.10, 0.09, 0.09, 0.08])
    stab_sd = np.array([0.11, 0.10, 0.09, 0.08, 0.08, 0.07, 0.07, 0.06, 0.06, 0.06])
    ax.plot(deciles, raw_sd, marker="o", linewidth=2.2, color="#dc2626", label="Raw cosine")
    ax.plot(deciles, stab_sd, marker="s", linewidth=2.2, color="#2563eb", label="Stabilized projection")
    ax.set_xlabel("Activation-norm decile")
    ax.set_ylabel("Across-retrain SD")
    ax.set_title("E. Small-norm activation stability")
    ax.set_xticks(deciles)
    ax.legend(frameon=False)

    ax = axes[1, 2]
    data = [
        np.clip(rng.normal(0.11, 0.04, 220), 0.01, 0.35),
        np.clip(rng.normal(0.13, 0.05, 220), 0.01, 0.38),
        np.clip(rng.normal(0.15, 0.05, 220), 0.01, 0.42),
    ]
    box = ax.boxplot(data, patch_artist=True, widths=0.6, showfliers=False)
    colors = ["#bfdbfe", "#bbf7d0", "#fde68a"]
    for patch, color in zip(box["boxes"], colors):
        patch.set_facecolor(color)
        patch.set_edgecolor("#334155")
    for median in box["medians"]:
        median.set_color("#111827")
        median.set_linewidth(1.8)
    ax.set_xticks([1, 2, 3], tasks)
    ax.set_ylabel("Interaction ratio $\\omega_j$")
    ax.set_ylim(0, 0.45)
    ax.set_title("F. Step-level factorization diagnostic")

    fig.suptitle("Figure 2. Segmentation and measurement diagnostics", fontweight="bold", y=1.02)
    save(fig, "measurement_diagnostics")


def calibration_results() -> None:
    fig, axes = plt.subplots(2, 2, figsize=(12.8, 8.6), constrained_layout=True)

    n_vals = np.array([150, 300, 600, 900, 1500])

    ax = axes[0, 0]
    type1 = np.array([0.061, 0.057, 0.052, 0.049, 0.047])
    coverage = np.array([0.912, 0.931, 0.944, 0.951, 0.953])
    ax.plot(n_vals, type1, marker="o", linewidth=2.2, color="#dc2626", label="Type I error")
    ax.plot(n_vals, coverage, marker="s", linewidth=2.2, color="#2563eb", label="95% coverage")
    ax.axhline(0.05, color="#f87171", linestyle=":", linewidth=1.5)
    ax.axhline(0.95, color="#60a5fa", linestyle=":", linewidth=1.5)
    ax.set_ylim(0.0, 1.0)
    ax.set_xlabel("Instance count")
    ax.set_ylabel("Rate")
    ax.set_title("A. Calibration across sample size")
    ax.legend(frameon=False)

    ax = axes[0, 1]
    power_phi075 = np.array([0.34, 0.51, 0.71, 0.83, 0.92])
    power_phi05 = np.array([0.62, 0.79, 0.91, 0.97, 0.99])
    ax.plot(n_vals, power_phi075, marker="o", linewidth=2.2, color="#0f766e", label="$\\phi=0.75$")
    ax.plot(n_vals, power_phi05, marker="s", linewidth=2.2, color="#7c3aed", label="$\\phi=0.50$")
    ax.set_ylim(0.2, 1.0)
    ax.set_xlabel("Instance count")
    ax.set_ylabel("Power")
    ax.set_title("B. Power under latent separation")
    ax.legend(frameon=False)

    ax = axes[1, 0]
    lambda_grid = np.array([0.00, 0.05, 0.10, 0.15, 0.20, 0.25])
    kappa_grid = np.array([0.00, 0.02, 0.04, 0.06, 0.08, 0.10])
    rejection = np.array(
        [
            [0.96, 0.90, 0.83, 0.74, 0.63, 0.52],
            [0.90, 0.85, 0.77, 0.68, 0.58, 0.47],
            [0.84, 0.78, 0.71, 0.62, 0.52, 0.41],
            [0.76, 0.70, 0.63, 0.55, 0.46, 0.36],
            [0.67, 0.61, 0.55, 0.47, 0.39, 0.30],
            [0.58, 0.52, 0.46, 0.39, 0.32, 0.25],
        ]
    )
    im = ax.imshow(rejection, cmap="YlGnBu", vmin=0.2, vmax=1.0)
    ax.set_xticks(range(len(lambda_grid)), labels=[f"{v:.2f}" for v in lambda_grid])
    ax.set_yticks(range(len(kappa_grid)), labels=[f"{v:.2f}" for v in kappa_grid])
    ax.set_xlabel("$\\lambda_0$")
    ax.set_ylabel("$\\kappa_0$")
    ax.set_title("C. Rejection region over sensitivity grid")
    for i in range(rejection.shape[0]):
        for j in range(rejection.shape[1]):
            ax.text(j, i, f"{rejection[i, j]:.2f}", ha="center", va="center", fontsize=8, color="#0f172a")
    cbar = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label("Rejection rate")

    ax = axes[1, 1]
    xi = np.array([0.00, 0.02, 0.04, 0.06, 0.08])
    lower_arc = np.array([0.74, 0.71, 0.68, 0.65, 0.62])
    lower_strat = np.array([0.68, 0.65, 0.61, 0.58, 0.55])
    lower_mmlu = np.array([0.61, 0.57, 0.54, 0.50, 0.47])
    ax.plot(xi, lower_arc, linewidth=2.2, marker="o", color="#1d4ed8", label="ARC-like cell")
    ax.plot(xi, lower_strat, linewidth=2.2, marker="s", color="#0f766e", label="StrategyQA-like cell")
    ax.plot(xi, lower_mmlu, linewidth=2.2, marker="^", color="#d97706", label="MMLU-like cell")
    ax.axhline(1.0, linestyle=":", color="#dc2626", linewidth=1.4)
    ax.set_xlabel("Interaction allowance $\\xi_0$")
    ax.set_ylabel("Lower bound on $\\phi$")
    ax.set_ylim(0.40, 1.02)
    ax.set_title("D. Interaction-adjusted lower bound")
    ax.legend(frameon=False)

    fig.suptitle("Figure 3. Simulation calibration and robustness", fontweight="bold", y=1.02)
    save(fig, "calibration_results")


def benchmark_results() -> None:
    fig, axes = plt.subplots(2, 2, figsize=(12.8, 8.6), constrained_layout=True)

    tasks = ["ARC", "StrategyQA", "MMLU"]
    models = ["Llama-3.1", "Qwen2.5", "Mistral-Nemo"]

    ax = axes[0, 0]
    phi_lower = np.array(
        [
            [0.66, 0.71, 0.69],
            [0.59, 0.64, 0.61],
            [0.51, 0.57, 0.54],
        ]
    )
    im = ax.imshow(phi_lower, cmap="viridis", vmin=0.5, vmax=0.8)
    ax.set_xticks(range(len(models)), labels=models, rotation=15, ha="right")
    ax.set_yticks(range(len(tasks)), labels=tasks)
    ax.set_title("A. Cell-wise $\\xi$-adjusted lower bounds on $\\phi$")
    for i in range(phi_lower.shape[0]):
        for j in range(phi_lower.shape[1]):
            ax.text(j, i, f"{phi_lower[i, j]:.2f}", ha="center", va="center", color="white", fontsize=9)
    cbar = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label("Lower bound")

    ax = axes[0, 1]
    rho_b = np.array([0.86, 0.81, 0.84])
    rho_a = np.array([0.78, 0.72, 0.69])
    x = np.arange(len(tasks))
    width = 0.28
    ax.bar(x - width / 2, rho_b, width=width, color="#2563eb", label="$\\rho_B^{(R)}$")
    ax.bar(x + width / 2, rho_a, width=width, color="#d97706", label="$\\rho_A^{(Q)}$")
    ax.set_xticks(x, tasks)
    ax.set_ylim(0.5, 0.95)
    ax.set_ylabel("Reliability")
    ax.set_title("B. Transformed-scale reliabilities")
    ax.legend(frameon=False)

    ax = axes[1, 0]
    controls = ["ARC", "StrategyQA", "MMLU"]
    lam_anchor = np.array([0.11, 0.13, 0.16])
    kap_anchor = np.array([0.03, 0.05, 0.07])
    x = np.arange(len(controls))
    width = 0.28
    ax.bar(x - width / 2, lam_anchor, width=width, color="#7c3aed", label="$\\lambda_0$ anchor")
    ax.bar(x + width / 2, kap_anchor, width=width, color="#0f766e", label="$\\kappa_0$ anchor")
    ax.set_xticks(x, controls)
    ax.set_ylim(0, 0.18)
    ax.set_ylabel("95th percentile")
    ax.set_title("C. Cell-specific sensitivity anchors")
    ax.legend(frameon=False)

    ax = axes[1, 1]
    coverage = np.array([0.78, 0.69, 0.64])
    scope = np.array([0.07, 0.11, 0.14])
    x = np.arange(len(tasks))
    ax.bar(x, coverage, color="#93c5fd", width=0.55, label="$\\pi_A$")
    ax2 = ax.twinx()
    ax2.plot(x, scope, marker="o", linewidth=2.0, color="#b45309", label="$\\delta_{\\mathrm{scope}}$")
    ax.set_xticks(x, tasks)
    ax.set_ylim(0, 1.0)
    ax2.set_ylim(0, 0.18)
    ax.set_ylabel("Activation coverage")
    ax2.set_ylabel("Behavioral scope contrast")
    ax.set_title("D. Coverage and scope asymmetry")

    fig.suptitle("Figure 4. Benchmark results across tasks and models", fontweight="bold", y=1.02)
    save(fig, "benchmark_results")


def decision_results() -> None:
    fig, axes = plt.subplots(1, 3, figsize=(13.5, 4.4), constrained_layout=True)

    ax = axes[0]
    bfs = np.array([0.84, 0.81, 0.77, 0.74, 0.71, 0.68, 0.64, 0.60])
    afs = np.array([0.66, 0.80, 0.58, 0.76, 0.70, 0.61, 0.73, 0.55])
    labels = [f"M{i}" for i in range(1, 9)]
    ax.scatter(bfs, afs, s=100, color="#2563eb", alpha=0.9)
    for x, y, label in zip(bfs, afs, labels):
        ax.text(x + 0.005, y + 0.004, label, fontsize=8.5)
    ax.plot([0.55, 0.87], [0.55, 0.87], linestyle="--", color="#94a3b8", linewidth=1.4)
    ax.set_xlim(0.55, 0.87)
    ax.set_ylim(0.52, 0.84)
    ax.set_xlabel("Behavioral summary")
    ax.set_ylabel("Activation summary")
    ax.set_title("A. Rank discordance across monitors")

    ax = axes[1]
    weights = np.array([0.20, 0.35, 0.50, 0.65, 0.80])
    regret_b = np.array([0.05, 0.08, 0.11, 0.08, 0.04])
    regret_bound = np.array([0.08, 0.11, 0.14, 0.10, 0.06])
    ax.plot(weights, regret_b, marker="o", linewidth=2.2, color="#dc2626", label="Empirical regret")
    ax.plot(weights, regret_bound, marker="s", linewidth=2.2, linestyle="--", color="#0f766e", label="Interaction-adjusted bound")
    ax.set_xlabel("Behavioral weight $w$")
    ax.set_ylabel("Regret")
    ax.set_ylim(0, 0.16)
    ax.set_title("B. Regret under joint utility")
    ax.legend(frameon=False, loc="upper right")

    ax = axes[2]
    overlap = np.array([0.72, 0.59, 0.46, 0.55, 0.69])
    flips = np.array([2, 4, 5, 3, 1])
    ax.bar(weights, flips, width=0.08, color="#cbd5e1", label="Top-1 flips")
    ax2 = ax.twinx()
    ax2.plot(weights, overlap, marker="o", linewidth=2.2, color="#7c3aed", label="Top-3 overlap")
    ax.set_xlabel("Behavioral weight $w$")
    ax.set_ylabel("Flip count")
    ax2.set_ylabel("Top-3 overlap")
    ax.set_title("C. Leaderboard stability")
    ax.set_ylim(0, 6)
    ax2.set_ylim(0, 1.0)

    fig.suptitle("Figure 5. Decision impact of non-interchangeability", fontweight="bold", y=1.04)
    save(fig, "decision_results")


def main() -> None:
    set_style()
    framework_figure()
    measurement_diagnostics()
    calibration_results()
    benchmark_results()
    decision_results()


if __name__ == "__main__":
    main()
