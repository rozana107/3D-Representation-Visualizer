from __future__ import annotations

from pathlib import Path

import trimesh


def load_mesh(
    path: str | Path,
    *,
    merge_vertices: bool = True,
    require_watertight: bool = False,
) -> trimesh.Trimesh:
    """Load a mesh from a file.

    Args:
        path: The path to the mesh file.
        merge_vertices: Whether to merge duplicate vertices.
        require_watertight: Whether to reject non-watertight meshes.

    Returns:
        A trimesh.Trimesh object representing the loaded mesh.
    """
    path = Path(path).expanduser().resolve()

    if not path.exists():
        raise FileNotFoundError(f"Mesh file not found: {path}")

    mesh = trimesh.load(path, force="mesh")

    if not isinstance(mesh, trimesh.Trimesh):
        raise TypeError(f"Loaded object is not a Trimesh: {type(mesh)}")

    if mesh.faces is None or len(mesh.faces) == 0:
        raise ValueError("Mesh has no faces")

    if merge_vertices:
        mesh.merge_vertices()

    if require_watertight and not mesh.is_watertight:
        raise ValueError("Mesh is not watertight")

    return mesh


# Example usage
# mesh = load_mesh("mesh.ply")
# mesh.export("copy_mesh.ply")
# print(mesh)