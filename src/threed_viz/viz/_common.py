"""Backend-agnostic helpers shared by viz modules."""

from __future__ import annotations

from typing import Any

import numpy as np
import trimesh


def as_points_array(obj: Any) -> np.ndarray:
    """Coerce common point-like inputs into an ``(N, 3)`` float array.

    Accepts ``numpy.ndarray``, ``trimesh.PointCloud``, ``trimesh.Trimesh``
    (uses its vertices), or any iterable of 3-tuples.
    """
    if isinstance(obj, np.ndarray):
        arr = obj
    elif isinstance(obj, (trimesh.PointCloud, trimesh.Trimesh)):
        arr = np.asarray(obj.vertices)
    else:
        arr = np.asarray(obj, dtype=float)

    if arr.ndim != 2 or arr.shape[1] != 3:
        raise ValueError(f"points must have shape (N, 3), got {arr.shape}")
    return arr.astype(float, copy=False)


def axis_bounds(points: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Return ``(min_xyz, max_xyz)`` per-axis bounds of a point set."""
    points = np.asarray(points)
    return points.min(axis=0), points.max(axis=0)


def equal_axis_limits(
    min_xyz: np.ndarray,
    max_xyz: np.ndarray,
    *,
    pad: float = 0.05,
) -> tuple[np.ndarray, np.ndarray]:
    """Expand per-axis bounds so each axis covers the same range.

    Used to render 3D plots with a true 1:1:1 aspect ratio. ``pad`` adds a
    fractional margin around the data (e.g. ``0.05`` = 5%).
    """
    min_xyz = np.asarray(min_xyz, dtype=float)
    max_xyz = np.asarray(max_xyz, dtype=float)
    center = 0.5 * (min_xyz + max_xyz)
    half = 0.5 * float((max_xyz - min_xyz).max())
    half = half * (1.0 + pad) if half > 0 else 1.0
    return center - half, center + half


def coord_color_values(points: np.ndarray, axis: str = "z") -> np.ndarray:
    """Return a 1-D scalar per point based on a coordinate axis.

    Useful as a default color signal so demos look good without picking a
    palette manually. ``axis`` is one of ``"x"``, ``"y"``, ``"z"``.
    """
    idx = {"x": 0, "y": 1, "z": 2}[axis.lower()]
    return np.asarray(points)[:, idx]
