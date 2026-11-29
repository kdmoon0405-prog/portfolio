"""Reproducible calibration evaluation and figure generation script."""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from calibration import fit_inverse_model, fit_linear_model

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
FIG_DIR = ROOT / "figures"


def load_csv(path: Path) -> list[dict[str, str]]:
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def compute_metrics(gt_cm: np.ndarray, pred_cm: np.ndarray) -> dict[str, float]:
    abs_err = np.abs(pred_cm - gt_cm)
    return {
        "mae_cm": float(np.mean(abs_err)),
        "rmse_cm": float(np.sqrt(np.mean((pred_cm - gt_cm) ** 2))),
        "max_cm": float(np.max(abs_err)),
        "mape_pct": float(np.mean(abs_err / gt_cm) * 100.0),
    }


def main() -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Calibration fit (linear vs inverse nonlinear)
    calib = load_csv(DATA_DIR / "calibration_samples.csv")
    gt_m = np.array([float(r["gt_d_m"]) for r in calib])
    z_raw = np.array([float(r["z_raw"]) for r in calib])

    lin = fit_linear_model(z_raw, gt_m)
    inv = fit_inverse_model(z_raw, gt_m)

    pred_lin_cm = lin.predict(z_raw) * 100.0
    pred_inv_cm = inv.predict(z_raw) * 100.0
    gt_cm = gt_m * 100.0

    m_lin = compute_metrics(gt_cm, pred_lin_cm)
    m_inv = compute_metrics(gt_cm, pred_inv_cm)

    print("=== Calibration Set (0.4m - 2.0m, 12 distances) ===")
    print(f"Linear model    : d = {lin.a:.6f} * z + {lin.b:.4f}")
    print(f"  MAE={m_lin['mae_cm']:.3f} cm | RMSE={m_lin['rmse_cm']:.3f} cm | Max={m_lin['max_cm']:.3f} cm")
    print(f"Inverse model   : d = {inv.a:.4f} / (z + {inv.b:.4f}) + {inv.c:.4f}")
    print(f"  MAE={m_inv['mae_cm']:.3f} cm | RMSE={m_inv['rmse_cm']:.3f} cm | Max={m_inv['max_cm']:.3f} cm")

    # 2. Test-set summary (11 distances from Excel)
    test = load_csv(DATA_DIR / "testset_results.csv")
    t_gt = np.array([float(r["gt_cm"]) for r in test])
    t_pred = np.array([float(r["pred_cm"]) for r in test])
    m_test = compute_metrics(t_gt, t_pred)

    print("\n=== Held-Out Test Set (0.4m - 2.0m, 11 images) ===")
    print(
        f"Calibrated Model: MAE={m_test['mae_cm']:.2f} cm | RMSE={m_test['rmse_cm']:.2f} cm | "
        f"Max={m_test['max_cm']:.2f} cm | Mean Error Rate={m_test['mape_pct']:.2f}%"
    )

    # Plot 1: Calibration curve (z_raw vs gt_d)
    z_grid = np.linspace(z_raw.min() * 0.96, z_raw.max() * 1.03, 300)
    plt.figure(figsize=(7.5, 4.8), dpi=160)
    plt.scatter(z_raw, gt_cm, color="#0f172a", s=45, zorder=4, label="Ground Truth (Tape Measure)")
    plt.plot(z_grid, lin.predict(z_grid) * 100.0, "--", color="#94a3b8", lw=2,
             label=f"Linear Fit (MAE {m_lin['mae_cm']:.2f} cm)")
    plt.plot(z_grid, inv.predict(z_grid) * 100.0, "-", color="#1d4ed8", lw=2.5,
             label=f"Inverse Fit d=a/(z+b)+c (MAE {m_inv['mae_cm']:.2f} cm)")
    plt.xlabel("Raw Relative Depth (z_med)")
    plt.ylabel("Physical Distance (cm)")
    plt.title("Monocular Depth Calibration: Linear vs. Nonlinear Inverse Model")
    plt.grid(True, linestyle=":", alpha=0.6)
    plt.legend(frameon=True)
    plt.tight_layout()
    plt.savefig(FIG_DIR / "calibration_curve.png")
    plt.close()

    # Plot 2: Held-out test set prediction vs ground truth & absolute error
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.4), dpi=160)
    ax1.plot([35, 205], [35, 205], "k--", lw=1.2, label="Ideal (y = x)")
    ax1.scatter(t_gt, t_pred, color="#1d4ed8", s=48, zorder=4, label="Calibrated Prediction")
    ax1.set_xlabel("Ground Truth Distance (cm)")
    ax1.set_ylabel("Predicted Distance (cm)")
    ax1.set_title("Test Set: Ground Truth vs. Predicted")
    ax1.grid(True, linestyle=":", alpha=0.6)
    ax1.legend()

    abs_err = np.abs(t_pred - t_gt)
    ax2.bar(range(len(t_gt)), abs_err, color="#2563eb", alpha=0.85, width=0.62)
    ax2.axhline(m_test["mae_cm"], color="#dc2626", linestyle="--", lw=1.5,
                label=f"MAE = {m_test['mae_cm']:.2f} cm")
    ax2.set_xticks(range(len(t_gt)))
    ax2.set_xticklabels([f"{int(x)}" for x in t_gt], fontsize=8.5)
    ax2.set_xlabel("Ground Truth Distance (cm)")
    ax2.set_ylabel("Absolute Error (cm)")
    ax2.set_title("Test Set Absolute Error by Distance")
    ax2.grid(True, axis="y", linestyle=":", alpha=0.6)
    ax2.legend()

    plt.tight_layout()
    plt.savefig(FIG_DIR / "testset_evaluation.png")
    plt.close()
    print(f"\nSaved figures to {FIG_DIR}")


if __name__ == "__main__":
    main()
