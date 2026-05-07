"""Convert meshes into point-cloud representations.

This module exposes small helpers to turn a ``trimesh.Trimesh`` into points
that approximate the surface (uniform-ish sampling), optionally with Gaussian
noise. Visualization helpers live under ``threed_viz.viz``; this module is
purely about geometry and arrays.
"""

from __future__ import annotations

import numpy as np
import trimesh


def sample_surface_points(
    mesh: trimesh.Trimesh,
    count: int,
    *,
    seed: int | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Uniformly sample points on the surface of a triangle mesh.

    Uses ``trimesh.sample.sample_surface``, which picks faces with probability
    proportional to area and then samples a point uniformly inside each face,
    so the result is a (roughly) area-uniform set of surface points.

    Args:
        mesh: Source triangle mesh.
        count: Number of surface samples to return.
        seed: Optional integer used to seed numpy's global RNG so the
            sampling is reproducible across runs.

    Returns:
        A tuple ``(points, face_indices)`` where ``points`` has shape
        ``(count, 3)`` and ``face_indices`` has shape ``(count,)`` and tells
        which face each sample came from (useful for normals / colors).
    """
    if not isinstance(mesh, trimesh.Trimesh):
        raise TypeError(f"Expected trimesh.Trimesh, got {type(mesh)!r}")
    if count <= 0:
        raise ValueError(f"count must be positive, got {count}")
    if len(mesh.faces) == 0:
        raise ValueError("Mesh has no faces to sample from")

    if seed is not None:
        np.random.seed(seed)

    points, face_indices = trimesh.sample.sample_surface(mesh, count)
    return np.asarray(points), np.asarray(face_indices)


def add_isotropic_noise(
    points: np.ndarray,
    sigma: float,
    *,
    rng: np.random.Generator | None = None,
) -> np.ndarray:
    """Return ``points`` perturbed by isotropic Gaussian noise.

    Args:
        points: Array of shape ``(N, 3)``.
        sigma: Standard deviation of the Gaussian noise. ``0`` returns a copy
            of the input unchanged.
        rng: Optional numpy ``Generator``; created with ``default_rng()``
            when not provided.

    Returns:
        New array of shape ``(N, 3)``.
    """
    points = np.asarray(points)
    if points.ndim != 2 or points.shape[1] != 3:
        raise ValueError(f"points must have shape (N, 3), got {points.shape}")
    if sigma < 0:
        raise ValueError(f"sigma must be non-negative, got {sigma}")
    if sigma == 0:
        return points.copy()

    rng = rng if rng is not None else np.random.default_rng()
    return points + rng.normal(loc=0.0, scale=sigma, size=points.shape)


def mesh_to_point_cloud(
    mesh: trimesh.Trimesh,
    n_points: int,
    *,
    noise_sigma: float = 0.0,
    seed: int | None = None,
) -> trimesh.PointCloud:
    """Convert a triangle mesh into a ``trimesh.PointCloud`` via surface sampling.

    Wraps :func:`sample_surface_points` and optionally adds isotropic Gaussian
    noise so users can demo "clean" vs "scanned-looking" point clouds.

    Args:
        mesh: Source triangle mesh.
        n_points: Number of points to sample on the surface.
        noise_sigma: Standard deviation of optional Gaussian noise applied to
            the sampled points (in the mesh's coordinate units). ``0`` skips
            noise.
        seed: Optional integer used to seed both the surface sampler and the
            noise generator for reproducible results.

    Returns:
        A ``trimesh.PointCloud`` whose ``vertices`` are the sampled points.
    """
    points, _ = sample_surface_points(mesh, n_points, seed=seed)

    if noise_sigma > 0:
        rng = np.random.default_rng(seed)
        points = add_isotropic_noise(points, noise_sigma, rng=rng)

    return trimesh.PointCloud(vertices=points)


def mesh_vertices(mesh: trimesh.Trimesh) -> np.ndarray:
    """Return the raw vertex array of a mesh as ``(N, 3)`` floats.

    Useful as a teaching contrast against :func:`sample_surface_points`:
    raw vertices are biased toward high-curvature regions and small faces,
    while area-weighted surface sampling spreads points more evenly.
    """
    if not isinstance(mesh, trimesh.Trimesh):
        raise TypeError(f"Expected trimesh.Trimesh, got {type(mesh)!r}")
    return np.asarray(mesh.vertices, dtype=float)


__all__ = [
    "add_isotropic_noise",
    "mesh_to_point_cloud",
    "mesh_vertices",
    "sample_surface_points",
]
