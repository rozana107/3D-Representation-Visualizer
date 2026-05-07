"""Static 3D scatter plots of point clouds using Matplotlib."""

from __future__ import annotations

from typing import Any

import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401  (registers '3d' projection)

from threed_viz.viz._common import (
    as_points_array,
    axis_bounds,
    coord_color_values,
    equal_axis_limits,
)


def plot_points(
    points: Any,
    *,
    color: Any | None = None,
    size: float = 2.0,
    cmap: str = "viridis",
    equal_aspect: bool = True,
    title: str | None = None,
    ax: Any | None = None,
    figsize: tuple[float, float] = (6, 6),
) -> tuple[Any, Any]:
    """Render a 3D scatter plot of a point set.

    Args:
        points: ``(N, 3)`` array, ``trimesh.PointCloud``, or ``trimesh.Trimesh``.
        color: A single Matplotlib color, an array of per-point scalars, or
            ``None`` to color by Z coordinate.
        size: Marker size in points.
        cmap: Matplotlib colormap name (used when ``color`` is scalar/None).
        equal_aspect: If True, expand axis limits so the 3D box is a cube.
        title: Optional plot title.
        ax: Existing 3D axis to draw into (created if ``None``).
        figsize: Figure size when creating a new figure.

    Returns:
        ``(fig, ax)`` tuple. The caller decides whether to ``plt.show()``
        or ``fig.savefig(...)``.
    """
    pts = as_points_array(points)

    if ax is None:
        fig = plt.figure(figsize=figsize)
        ax = fig.add_subplot(111, projection="3d")
    else:
        fig = ax.figure

    if color is None:
        c = coord_color_values(pts, axis="z")
        scatter_kwargs = {"c": c, "cmap": cmap}
    elif isinstance(color, np.ndarray) and color.ndim == 1 and color.shape[0] == pts.shape[0]:
        scatter_kwargs = {"c": color, "cmap": cmap}
    else:
        scatter_kwargs = {"c": color}

    ax.scatter(pts[:, 0], pts[:, 1], pts[:, 2], s=size, **scatter_kwargs)

    if equal_aspect:
        lo, hi = equal_axis_limits(*axis_bounds(pts))
        ax.set_xlim(lo[0], hi[0])
        ax.set_ylim(lo[1], hi[1])
        ax.set_zlim(lo[2], hi[2])
        try:
            ax.set_box_aspect((1, 1, 1))
        except (AttributeError, ValueError):
            pass

    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_zlabel("z")
    if title:
        ax.set_title(title)

    return fig, ax


__all__ = ["plot_points"]
