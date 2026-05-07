"""Procedural triangle-mesh factories for the demo objects.

Default export paths point inside ``src/examples/`` so ad-hoc runs don't
litter the repository root with ``.ply`` files.
"""

from __future__ import annotations

from pathlib import Path

import trimesh


EXAMPLES_DIR = Path(__file__).resolve().parents[2] / "examples"
DEFAULT_SPHERE_PATH = EXAMPLES_DIR / "sphere.ply"
DEFAULT_TORUS_PATH = EXAMPLES_DIR / "torus.ply"


def _export_mesh(mesh: trimesh.Trimesh, export_path: str | Path | None) -> None:
    if export_path is None:
        return
    path = Path(export_path).expanduser().resolve()
    path.parent.mkdir(parents=True, exist_ok=True)
    mesh.export(path)


def unit_sphere_mesh(
    *,
    radius: float = 1.0,
    subdivisions: int = 3,
    export_path: str | Path | None = DEFAULT_SPHERE_PATH,
) -> trimesh.Trimesh:
    """Create a unit-icosphere triangle mesh.

    Args:
        radius: Sphere radius.
        subdivisions: Icosphere subdivision level (higher = smoother).
        export_path: Optional path to export the resulting mesh. Defaults to
            ``src/examples/sphere.ply``. Pass ``None`` to skip writing to disk.

    Returns:
        A ``trimesh.Trimesh`` for the unit sphere.
    """
    mesh = trimesh.creation.icosphere(subdivisions=subdivisions, radius=radius)
    _export_mesh(mesh, export_path)
    return mesh


def unit_torus_mesh(
    *,
    major_radius: float = 1.0,
    minor_radius: float = 0.25,
    major_sections: int = 48,
    minor_sections: int = 24,
    export_path: str | Path | None = DEFAULT_TORUS_PATH,
) -> trimesh.Trimesh:
    """Create a torus triangle mesh.

    Args:
        major_radius: Distance from the center of the tube to the center of
            the torus.
        minor_radius: Radius of the tube cross-section.
        major_sections: Number of segments around the major (large) ring.
        minor_sections: Number of segments around the minor (tube) ring.
        export_path: Optional path to export the resulting mesh. Defaults to
            ``src/examples/torus.ply``. Pass ``None`` to skip writing to disk.

    Returns:
        A ``trimesh.Trimesh`` for the torus.
    """
    mesh = trimesh.creation.torus(
        major_radius=major_radius,
        minor_radius=minor_radius,
        major_sections=major_sections,
        minor_sections=minor_sections,
    )
    _export_mesh(mesh, export_path)
    return mesh


__all__ = [
    "DEFAULT_SPHERE_PATH",
    "DEFAULT_TORUS_PATH",
    "EXAMPLES_DIR",
    "unit_sphere_mesh",
    "unit_torus_mesh",
]


if __name__ == "__main__":
    sphere = unit_sphere_mesh()
    torus = unit_torus_mesh()
    print(sphere)
    print(torus)
    print("Exported to:", DEFAULT_SPHERE_PATH, "and", DEFAULT_TORUS_PATH)
