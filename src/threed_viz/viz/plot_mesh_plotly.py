"""Interactive 3D mesh rendering using Plotly's Mesh3d."""

from __future__ import annotations

from typing import Any

import numpy as np
import plotly.graph_objects as go
import trimesh

from threed_viz.viz._common import axis_bounds, equal_axis_limits


def plot_mesh(
    mesh: trimesh.Trimesh,
    *,
    color: Any = "lightsteelblue",
    opacity: float = 1.0,
    show_edges: bool = False,
    edge_color: str = "black",
    flat_shading: bool = True,
    equal_aspect: bool = True,
    title: str | None = None,
) -> go.Figure:
    """Build an interactive triangle-mesh ``Figure``.

    Args:
        mesh: A ``trimesh.Trimesh``.
        color: Mesh fill color (CSS string).
        opacity: Surface opacity in ``[0, 1]``.
        show_edges: If True, overlay triangle edges as line segments.
        edge_color: CSS color for edges when ``show_edges=True``.
        flat_shading: If True, use flat shading (more "facet" look).
        equal_aspect: If True, set scene so axes share the same range.
        title: Optional figure title.

    Returns:
        A ``plotly.graph_objects.Figure``.
    """
    if not isinstance(mesh, trimesh.Trimesh):
        raise TypeError(f"Expected trimesh.Trimesh, got {type(mesh)!r}")

    verts = np.asarray(mesh.vertices)
    faces = np.asarray(mesh.faces)

    data: list[Any] = [
        go.Mesh3d(
            x=verts[:, 0],
            y=verts[:, 1],
            z=verts[:, 2],
            i=faces[:, 0],
            j=faces[:, 1],
            k=faces[:, 2],
            color=color,
            opacity=opacity,
            flatshading=flat_shading,
            lighting=dict(ambient=0.6, diffuse=0.5, specular=0.2),
        )
    ]

    if show_edges:
        edge_x: list[float] = []
        edge_y: list[float] = []
        edge_z: list[float] = []
        for tri in faces:
            for a, b in ((tri[0], tri[1]), (tri[1], tri[2]), (tri[2], tri[0])):
                edge_x.extend([verts[a, 0], verts[b, 0], None])
                edge_y.extend([verts[a, 1], verts[b, 1], None])
                edge_z.extend([verts[a, 2], verts[b, 2], None])
        data.append(
            go.Scatter3d(
                x=edge_x, y=edge_y, z=edge_z,
                mode="lines",
                line=dict(color=edge_color, width=1),
                showlegend=False,
            )
        )

    fig = go.Figure(data=data)

    scene = dict(xaxis_title="x", yaxis_title="y", zaxis_title="z")
    if equal_aspect:
        lo, hi = equal_axis_limits(*axis_bounds(verts))
        scene.update(
            xaxis=dict(range=[lo[0], hi[0]]),
            yaxis=dict(range=[lo[1], hi[1]]),
            zaxis=dict(range=[lo[2], hi[2]]),
            aspectmode="cube",
        )

    fig.update_layout(title=title, scene=scene, margin=dict(l=0, r=0, b=0, t=40 if title else 0))
    return fig


__all__ = ["plot_mesh"]
