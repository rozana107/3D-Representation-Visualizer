"""Interactive 3D viewer based on Open3D.

Open3D opens its own GUI window. These helpers convert ``trimesh`` objects
or numpy arrays into Open3D geometries and call ``draw_geometries``.
"""

from __future__ import annotations

from typing import Any, Iterable

import numpy as np
import open3d as o3d
import trimesh

from threed_viz.viz._common import as_points_array


def _to_o3d_pointcloud(points: Any, color: Any | None = None) -> o3d.geometry.PointCloud:
    pts = as_points_array(points)
    pcd = o3d.geometry.PointCloud()
    pcd.points = o3d.utility.Vector3dVector(pts)
    if color is not None:
        rgb = _as_rgb_triplet(color)
        pcd.paint_uniform_color(rgb)
    return pcd


def _to_o3d_trianglemesh(mesh: trimesh.Trimesh, color: Any | None = None) -> o3d.geometry.TriangleMesh:
    if not isinstance(mesh, trimesh.Trimesh):
        raise TypeError(f"Expected trimesh.Trimesh, got {type(mesh)!r}")
    o3d_mesh = o3d.geometry.TriangleMesh()
    o3d_mesh.vertices = o3d.utility.Vector3dVector(np.asarray(mesh.vertices))
    o3d_mesh.triangles = o3d.utility.Vector3iVector(np.asarray(mesh.faces))
    o3d_mesh.compute_vertex_normals()
    if color is not None:
        o3d_mesh.paint_uniform_color(_as_rgb_triplet(color))
    return o3d_mesh


def _as_rgb_triplet(color: Any) -> list[float]:
    """Normalize a color spec into an Open3D-friendly ``[r, g, b]`` in ``[0, 1]``."""
    if isinstance(color, (tuple, list, np.ndarray)) and len(color) == 3:
        return [float(np.clip(c, 0.0, 1.0)) for c in color]
    named = {
        "red": [0.85, 0.15, 0.15],
        "green": [0.20, 0.65, 0.30],
        "blue": [0.20, 0.40, 0.85],
        "lightsteelblue": [0.69, 0.77, 0.87],
        "lightblue": [0.68, 0.85, 0.90],
        "gray": [0.6, 0.6, 0.6],
        "black": [0.0, 0.0, 0.0],
        "white": [1.0, 1.0, 1.0],
    }
    if isinstance(color, str) and color.lower() in named:
        return named[color.lower()]
    raise ValueError(f"Unsupported Open3D color spec: {color!r}")


def plot_points(
    points: Any,
    *,
    color: Any | None = None,
    point_size: float = 3.0,
    window_name: str = "Point Cloud",
    background_color: Any = (1.0, 1.0, 1.0),
) -> None:
    """Open an interactive Open3D window showing a point cloud."""
    pcd = _to_o3d_pointcloud(points, color=color)
    _draw([pcd], window_name=window_name, point_size=point_size, background_color=background_color)


def plot_mesh(
    mesh: trimesh.Trimesh,
    *,
    color: Any | None = "lightsteelblue",
    wireframe: bool = False,
    window_name: str = "Mesh",
    background_color: Any = (1.0, 1.0, 1.0),
) -> None:
    """Open an interactive Open3D window showing a triangle mesh."""
    o3d_mesh = _to_o3d_trianglemesh(mesh, color=color)
    _draw(
        [o3d_mesh],
        window_name=window_name,
        background_color=background_color,
        mesh_show_wireframe=wireframe,
    )


def show_geometries(
    *geometries: Any,
    window_name: str = "3D Viewer",
    point_size: float = 3.0,
    background_color: Any = (1.0, 1.0, 1.0),
    wireframe: bool = False,
) -> None:
    """Show any mix of meshes / point clouds / numpy arrays in one window.

    Each argument is auto-converted: ``trimesh.Trimesh`` -> ``TriangleMesh``,
    ``trimesh.PointCloud`` / ``np.ndarray`` -> ``PointCloud``. Already-Open3D
    geometries are passed through unchanged.
    """
    converted = [_auto_convert(g) for g in geometries]
    _draw(
        converted,
        window_name=window_name,
        point_size=point_size,
        background_color=background_color,
        mesh_show_wireframe=wireframe,
    )


def _auto_convert(g: Any) -> Any:
    if isinstance(g, (o3d.geometry.Geometry,)):
        return g
    if isinstance(g, trimesh.Trimesh):
        return _to_o3d_trianglemesh(g)
    if isinstance(g, (trimesh.PointCloud, np.ndarray, list, tuple)):
        return _to_o3d_pointcloud(g)
    raise TypeError(f"Unsupported geometry type for Open3D: {type(g)!r}")


def _draw(
    geoms: Iterable[Any],
    *,
    window_name: str,
    point_size: float = 3.0,
    background_color: Any = (1.0, 1.0, 1.0),
    mesh_show_wireframe: bool = False,
) -> None:
    vis = o3d.visualization.Visualizer()
    vis.create_window(window_name=window_name)
    for g in geoms:
        vis.add_geometry(g)

    opt = vis.get_render_option()
    opt.point_size = float(point_size)
    opt.background_color = np.asarray(_as_rgb_triplet(background_color)) if not isinstance(background_color, np.ndarray) else background_color
    opt.mesh_show_wireframe = bool(mesh_show_wireframe)

    vis.run()
    vis.destroy_window()


__all__ = ["plot_points", "plot_mesh", "show_geometries"]
