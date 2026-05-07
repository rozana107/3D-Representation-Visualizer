"""Interactive 3D scatter plots of point clouds using Plotly."""

from __future__ import annotations

from typing import Any

import numpy as np
import plotly.graph_objects as go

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
    colorscale: str = "Viridis",
    opacity: float = 1.0,
    equal_aspect: bool = True,
    title: str | None = None,
    show_colorbar: bool = False,
) -> go.Figure:
    """Build an interactive 3D scatter ``Figure``.

    Args:
        points: ``(N, 3)`` array, ``trimesh.PointCloud``, or ``trimesh.Trimesh``.
        color: A single CSS color string, a per-point scalar array, or
            ``None`` to color by Z coordinate.
        size: Marker size.
        colorscale: Plotly colorscale name (used when ``color`` is scalar/None).
        opacity: Marker opacity in ``[0, 1]``.
        equal_aspect: If True, set scene so axes share the same range.
        title: Optional figure title.
        show_colorbar: Whether to draw the scalar color bar.

    Returns:
        A ``plotly.graph_objects.Figure``. Call ``.show()`` to display in a
        notebook/browser, or ``.write_html(path)`` to save standalone HTML.
    """
    pts = as_points_array(points)

    if color is None:
        marker_color = coord_color_values(pts, axis="z")
        marker = dict(size=size, color=marker_color, colorscale=colorscale, opacity=opacity, showscale=show_colorbar)
    elif isinstance(color, np.ndarray) and color.ndim == 1 and color.shape[0] == pts.shape[0]:
        marker = dict(size=size, color=color, colorscale=colorscale, opacity=opacity, showscale=show_colorbar)
    else:
        marker = dict(size=size, color=color, opacity=opacity)

    fig = go.Figure(
        data=[
            go.Scatter3d(
                x=pts[:, 0],
                y=pts[:, 1],
                z=pts[:, 2],
                mode="markers",
                marker=marker,
            )
        ]
    )

    scene = dict(xaxis_title="x", yaxis_title="y", zaxis_title="z")
    if equal_aspect:
        lo, hi = equal_axis_limits(*axis_bounds(pts))
        scene.update(
            xaxis=dict(range=[lo[0], hi[0]]),
            yaxis=dict(range=[lo[1], hi[1]]),
            zaxis=dict(range=[lo[2], hi[2]]),
            aspectmode="cube",
        )

    fig.update_layout(title=title, scene=scene, margin=dict(l=0, r=0, b=0, t=40 if title else 0))
    return fig


__all__ = ["plot_points"]
