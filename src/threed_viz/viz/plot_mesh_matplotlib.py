"""Static 3D mesh rendering using Matplotlib's Poly3DCollection."""

from __future__ import annotations

from typing import Any

import matplotlib.pyplot as plt
import numpy as np
import trimesh
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from threed_viz.viz._common import axis_bounds, equal_axis_limits


def plot_mesh(
    mesh: trimesh.Trimesh,
    *,
    color: Any = "lightsteelblue",
    edge_color: Any | None = "black",
    opacity: float = 1.0,
    wireframe: bool = False,
    equal_aspect: bool = True,
    title: str | None = None,
    ax: Any | None = None,
    figsize: tuple[float, float] = (6, 6),
) -> tuple[Any, Any]:
    """Render a triangle mesh as filled / wireframe polygons.

    Args:
        mesh: A ``trimesh.Trimesh``.
        color: Face fill color (any Matplotlib color).
        edge_color: Color for triangle edges; pass ``None`` to hide edges.
        opacity: Face opacity in ``[0, 1]``.
        wireframe: If True, draw only edges (no fill).
        equal_aspect: If True, expand axis limits so the 3D box is a cube.
        title: Optional plot title.
        ax: Existing 3D axis to draw into (created if ``None``).
        figsize: Figure size when creating a new figure.

    Returns:
        ``(fig, ax)``.
    """
    if not isinstance(mesh, trimesh.Trimesh):
        raise TypeError(f"Expected trimesh.Trimesh, got {type(mesh)!r}")

    if ax is None:
        fig = plt.figure(figsize=figsize)
        ax = fig.add_subplot(111, projection="3d")
    else:
        fig = ax.figure

    verts = np.asarray(mesh.vertices)
    faces = np.asarray(mesh.faces)
    triangles = verts[faces]

    if wireframe:
        face_color = (0.0, 0.0, 0.0, 0.0)
        edge = edge_color if edge_color is not None else "black"
    else:
        face_color = color
        edge = edge_color

    poly = Poly3DCollection(
        triangles,
        facecolors=face_color,
        edgecolors=edge if edge is not None else "none",
        linewidths=0.3,
        alpha=opacity,
    )
    ax.add_collection3d(poly)

    if equal_aspect:
        lo, hi = equal_axis_limits(*axis_bounds(verts))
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


__all__ = ["plot_mesh"]
