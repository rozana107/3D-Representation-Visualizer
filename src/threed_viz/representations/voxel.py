"""Voxel grid representation built from a triangle mesh.

Pipeline: ``mesh -> axis-aligned bounding box -> grid centers ->
``mesh.contains`` occupancy test -> :class:`VoxelGrid`.

Visualization helpers for voxel grids live in
``threed_viz.viz.plot_voxel_plotly``.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import trimesh


@dataclass
class VoxelGrid:
    """Simple axis-aligned voxel grid representation.

    Attributes:
        occupancy: Boolean array of shape ``(nx, ny, nz)``. ``True`` means the
            voxel is occupied (i.e. its center is inside the source mesh).
        origin: Minimum xyz corner of the grid (lower corner of voxel
            ``(0, 0, 0)``).
        voxel_size: Edge length of each voxel.
    """

    occupancy: np.ndarray
    origin: np.ndarray
    voxel_size: float

    @property
    def shape(self) -> tuple[int, int, int]:
        return self.occupancy.shape

    @property
    def bounds(self) -> np.ndarray:
        """Actual axis-aligned bounds covered by the voxel grid.

        The upper corner is computed from ``origin + shape * voxel_size`` so
        it stays consistent with the discretization (which rounds the source
        bounding box up to a whole number of voxels).
        """
        upper = self.origin + np.asarray(self.shape) * self.voxel_size
        return np.stack([np.asarray(self.origin, dtype=float), upper])

    @property
    def occupied_indices(self) -> np.ndarray:
        """Integer ``(M, 3)`` grid indices of occupied voxels."""
        return np.argwhere(self.occupancy)

    @property
    def occupied_centers(self) -> np.ndarray:
        """``(M, 3)`` xyz centers of occupied voxels."""
        indices = self.occupied_indices
        return self.origin + (indices + 0.5) * self.voxel_size


def mesh_to_voxel_grid(
    mesh: trimesh.Trimesh,
    *,
    voxel_size: float = 0.05,
    padding: float = 0.0,
    require_watertight: bool = True,
) -> VoxelGrid:
    """Convert a mesh into a solid occupancy voxel grid.

    Samples voxel centers inside the (optionally padded) bounding box and
    uses ``mesh.contains(points)`` to decide which voxel centers are inside
    the mesh.

    Args:
        mesh: Input triangle mesh.
        voxel_size: Edge length of each voxel (mesh coordinate units).
        padding: Extra margin added around the mesh bounds before
            voxelization (same units as ``voxel_size``).
        require_watertight: If ``True``, reject non-watertight meshes because
            ``mesh.contains`` is unreliable on them. Set to ``False`` to
            voxelize anyway with the understanding that occupancy may be
            incorrect.

    Returns:
        A :class:`VoxelGrid` with solid inside-the-mesh occupancy.
    """
    if voxel_size <= 0:
        raise ValueError("voxel_size must be positive.")

    if mesh.faces is None or len(mesh.faces) == 0:
        raise ValueError("Input mesh has no faces.")

    if require_watertight and not mesh.is_watertight:
        raise ValueError(
            "mesh_to_voxel_grid with mesh.contains requires a watertight mesh. "
            "Pass require_watertight=False to voxelize anyway (results may be "
            "unreliable)."
        )

    bounds = mesh.bounds.astype(float).copy()
    if padding > 0:
        bounds[0] -= padding
        bounds[1] += padding

    min_corner = bounds[0]
    max_corner = bounds[1]

    extent = max_corner - min_corner
    grid_shape = np.ceil(extent / voxel_size).astype(int)
    grid_shape = np.maximum(grid_shape, 1)

    xs = min_corner[0] + (np.arange(grid_shape[0]) + 0.5) * voxel_size
    ys = min_corner[1] + (np.arange(grid_shape[1]) + 0.5) * voxel_size
    zs = min_corner[2] + (np.arange(grid_shape[2]) + 0.5) * voxel_size

    X, Y, Z = np.meshgrid(xs, ys, zs, indexing="ij")
    centers = np.column_stack([X.ravel(), Y.ravel(), Z.ravel()])

    inside = mesh.contains(centers)
    occupancy = inside.reshape(tuple(grid_shape))

    return VoxelGrid(
        occupancy=occupancy,
        origin=min_corner,
        voxel_size=voxel_size,
    )


__all__ = ["VoxelGrid", "mesh_to_voxel_grid"]
