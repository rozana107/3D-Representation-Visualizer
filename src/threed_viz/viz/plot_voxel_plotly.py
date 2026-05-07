"""Interactive Plotly visualizations for voxel-grid occupancy."""

from __future__ import annotations

import numpy as np
import plotly.graph_objects as go

from threed_viz.representations.voxel import VoxelGrid


def plot_voxel_centers(
    voxels: VoxelGrid,
    *,
    marker_size: float = 4.0,
    color: str | None = None,
    title: str = "Voxel grid: occupied centers",
) -> go.Figure:
    """Plot occupied voxel centers as a 3D scatter.

    Args:
        voxels: Voxel grid to visualize.
        marker_size: Marker size in pixels.
        color: Optional uniform CSS color. When ``None``, points are colored by
            their Z coordinate using the default Plotly colorscale.
        title: Figure title.
    """
    centers = voxels.occupied_centers

    marker = dict(size=marker_size, opacity=0.9)
    if color is None:
        marker.update(color=centers[:, 2], colorscale="Viridis")
    else:
        marker.update(color=color)

    fig = go.Figure(
        data=[
            go.Scatter3d(
                x=centers[:, 0],
                y=centers[:, 1],
                z=centers[:, 2],
                mode="markers",
                marker=marker,
            )
        ]
    )
    fig.update_layout(
        title=title,
        scene=dict(aspectmode="data", xaxis_title="x", yaxis_title="y", zaxis_title="z"),
        margin=dict(l=0, r=0, b=0, t=40 if title else 0),
    )
    return fig


def plot_voxel_isosurface(
    voxels: VoxelGrid,
    *,
    isovalue: float = 0.5,
    title: str = "Voxel grid: isosurface",
) -> go.Figure:
    """Plot a voxel grid as a Plotly isosurface at ``isovalue``.

    The grid centers are reconstructed from ``voxels.origin`` and
    ``voxels.voxel_size`` so the surface aligns with the underlying voxels.
    """
    nx, ny, nz = voxels.shape

    xs = voxels.origin[0] + (np.arange(nx) + 0.5) * voxels.voxel_size
    ys = voxels.origin[1] + (np.arange(ny) + 0.5) * voxels.voxel_size
    zs = voxels.origin[2] + (np.arange(nz) + 0.5) * voxels.voxel_size

    X, Y, Z = np.meshgrid(xs, ys, zs, indexing="ij")
    values = voxels.occupancy.astype(float)

    fig = go.Figure(
        data=[
            go.Isosurface(
                x=X.ravel(),
                y=Y.ravel(),
                z=Z.ravel(),
                value=values.ravel(),
                isomin=isovalue,
                isomax=1.0,
                surface_count=1,
                caps=dict(x_show=False, y_show=False, z_show=False),
            )
        ]
    )
    fig.update_layout(
        title=title,
        scene=dict(aspectmode="data", xaxis_title="x", yaxis_title="y", zaxis_title="z"),
        margin=dict(l=0, r=0, b=0, t=40 if title else 0),
    )
    return fig


__all__ = ["plot_voxel_centers", "plot_voxel_isosurface"]
