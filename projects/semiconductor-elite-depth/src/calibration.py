"""Monocular depth calibration and 3D distance measurement utilities.

Implements:
1. OpenCV checkerboard camera intrinsic calibration (7x10 pattern).
2. 21x21 ROI median depth extraction for noise-robust raw depth sampling.
3. Linear vs. nonlinear inverse regression (d = a / (z_med + b) + c) via SciPy.
4. Pinhole 3D back-projection and point-to-point Euclidean distance calculation.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Tuple

import numpy as np
from scipy.optimize import curve_fit


@dataclass(frozen=True)
class InverseModelParams:
    """Parameters for d = a / (z_med + b) + c."""

    a: float
    b: float
    c: float

    def predict(self, z_raw: np.ndarray | float) -> np.ndarray | float:
        return self.a / (np.asarray(z_raw, dtype=np.float64) + self.b) + self.c


@dataclass(frozen=True)
class LinearModelParams:
    """Parameters for d = a * z_med + b."""

    a: float
    b: float

    def predict(self, z_raw: np.ndarray | float) -> np.ndarray | float:
        return self.a * np.asarray(z_raw, dtype=np.float64) + self.b


def inverse_depth_func(z: np.ndarray, a: float, b: float, c: float) -> np.ndarray:
    return a / (z + b) + c


def fit_inverse_model(z_raw: np.ndarray, gt_distance_m: np.ndarray) -> InverseModelParams:
    """Fit d = a / (z_med + b) + c using nonlinear least squares."""
    z = np.asarray(z_raw, dtype=np.float64)
    d = np.asarray(gt_distance_m, dtype=np.float64)
    p0 = (1000.0, 0.0, 0.0)
    popt, _ = curve_fit(inverse_depth_func, z, d, p0=p0, maxfev=20000)
    return InverseModelParams(a=float(popt[0]), b=float(popt[1]), c=float(popt[2]))


def fit_linear_model(z_raw: np.ndarray, gt_distance_m: np.ndarray) -> LinearModelParams:
    """Fit baseline linear model d = a * z_med + b."""
    z = np.asarray(z_raw, dtype=np.float64)
    d = np.asarray(gt_distance_m, dtype=np.float64)
    slope, intercept = np.polyfit(z, d, 1)
    return LinearModelParams(a=float(slope), b=float(intercept))


def extract_roi_median_depth(depth_map: np.ndarray, u: int, v: int, window_size: int = 21) -> float:
    """Extract median depth in a square ROI centered at pixel (u, v)."""
    h, w = depth_map.shape[:2]
    half = window_size // 2
    u0, u1 = max(0, u - half), min(w, u + half + 1)
    v0, v1 = max(0, v - half), min(h, v + half + 1)
    return float(np.median(depth_map[v0:v1, u0:u1]))


def pixel_to_3d(
    u: float,
    v: float,
    depth_m: float,
    fx: float,
    fy: float,
    cx: float,
    cy: float,
) -> Tuple[float, float, float]:
    """Back-project pixel (u, v) with metric depth Z into camera 3D coordinates (X, Y, Z)."""
    x = (u - cx) * depth_m / fx
    y = (v - cy) * depth_m / fy
    return float(x), float(y), float(depth_m)


def point_to_point_distance_m(
    p1_uv: Tuple[int, int],
    p2_uv: Tuple[int, int],
    depth_map_m: np.ndarray,
    fx: float,
    fy: float,
    cx: float,
    cy: float,
    roi_window: int = 21,
) -> float:
    """Compute Euclidean 3D distance (m) between two image points using ROI median depths."""
    z1 = extract_roi_median_depth(depth_map_m, p1_uv[0], p1_uv[1], window_size=roi_window)
    z2 = extract_roi_median_depth(depth_map_m, p2_uv[0], p2_uv[1], window_size=roi_window)
    x1, y1, z1 = pixel_to_3d(p1_uv[0], p1_uv[1], z1, fx, fy, cx, cy)
    x2, y2, z2 = pixel_to_3d(p2_uv[0], p2_uv[1], z2, fx, fy, cx, cy)
    return float(np.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2 + (z1 - z2) ** 2))


def calibrate_camera_intrinsics(
    image_paths: Iterable[Path],
    pattern_size: Tuple[int, int] = (7, 10),
    square_size_mm: float = 25.0,
) -> Tuple[float, np.ndarray, np.ndarray]:
    """Estimate camera intrinsic matrix K and distortion coefficients from checkerboard images."""
    import cv2

    objp = np.zeros((pattern_size[0] * pattern_size[1], 3), np.float32)
    objp[:, :2] = np.mgrid[0 : pattern_size[0], 0 : pattern_size[1]].T.reshape(-1, 2) * square_size_mm

    objpoints, imgpoints = [], []
    image_shape = None
    criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001)

    for path in image_paths:
        img = cv2.imread(str(path))
        if img is None:
            continue
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        image_shape = gray.shape[::-1]
        found, corners = cv2.findChessboardCorners(gray, pattern_size, None)
        if found:
            refined = cv2.cornerSubPix(gray, corners, (11, 11), (-1, -1), criteria)
            objpoints.append(objp)
            imgpoints.append(refined)

    if not objpoints or image_shape is None:
        raise ValueError("No valid checkerboard corners detected in provided images.")

    rms, mtx, dist, _, _ = cv2.calibrateCamera(objpoints, imgpoints, image_shape, None, None)
    return float(rms), mtx, dist
