# 3D Representation Visualizer

Educational Python demos that show **the same 3D object** in multiple representations: **mesh**, **point cloud**, **voxel grid**, **signed distance field (SDF)**, and **Gaussian mixtures**, with room to grow toward simple **radiance-field** style visualization later.

## Goals

- Compare how geometry is stored and visualized across representations.
- Keep dependencies practical for teaching: NumPy, Matplotlib, Plotly, Trimesh, Open3D; optional PyTorch for learned SDFs.

## Features (roadmap)

| Representation      | Status |
|---------------------|--------|
| Triangle mesh       | Done |
| Point cloud         | Done |
| Voxel occupancy     | Planned |
| SDF (analytic / grid) | Planned |
| Gaussian blobs      | Planned |
| Radiance field      | Later   |

## Requirements

- Python **3.11+** (see `requires-python` in `pyproject.toml`)
- [uv](https://docs.astral.sh/uv/getting-started/installation/) — install once per machine for environments and dependency management

## Project setup 

This repo is a **uv project** (created with **`uv init`**). Dependencies are declared in **`pyproject.toml`** and pinned in **`uv.lock`** for reproducible installs—there is no root **`requirements.txt`**.

**Install/sync dependencies** (creates `.venv` when needed and installs from the lockfile):

```bash
uv sync
```

Use **`uv run`** so commands use the project environment without activating the venv, or activate `.venv` and run **`python`** normally:

```bash
.venv\Scripts\activate          # Windows (`source .venv/bin/activate` on macOS/Linux)
```

**Add or remove packages:** **`uv add <package>`** / **`uv remove <package>`** (updates `pyproject.toml` and `uv.lock`), or edit **`pyproject.toml`** and run **`uv sync`**.

**Optional ML stack** (e.g. PyTorch): **`uv add torch`**, or define **`[project.optional-dependencies]`** in `pyproject.toml` and install with **`uv sync --extra <name>`**.

Implementation phases are described in **`Plan.md`**.

## Quick start

From the repository root, install dependencies and run a quick sanity check:

```bash
uv sync
uv run python -c "from threed_viz.geometry.shapes import unit_sphere_mesh; m = unit_sphere_mesh(export_path=None); print(m); print('bounds:', m.bounds)"
```

Render an analytic sphere as an interactive Plotly HTML file (saved into `src/examples/`):

```bash
uv run python -c "from threed_viz.geometry.shapes import unit_sphere_mesh; from threed_viz.representations.point_cloud import mesh_to_point_cloud; from threed_viz.viz.plot_points_plotly import plot_points; pc = mesh_to_point_cloud(unit_sphere_mesh(export_path=None), 5000, noise_sigma=0.01, seed=0); plot_points(pc, title='Sphere point cloud').write_html('src/examples/sphere_points.html'); print('wrote src/examples/sphere_points.html')"
```

Generated `.ply` meshes from `unit_sphere_mesh()` / `unit_torus_mesh()` and demo HTML files default to `src/examples/`.

## Demo: Stanford Bunny mesh + sampled point cloud (Open3D)

Once `uv sync` has installed the dependencies, this one-liner downloads the bunny on first run, samples 20 000 surface points, and opens an interactive Open3D window showing the wireframe mesh together with the sampled points:

```bash
uv run python -c "from threed_viz.geometry.bunny import load_stanford_bunny; from threed_viz.representations.point_cloud import mesh_to_point_cloud; from threed_viz.viz.plot_open3d import show_geometries; b = load_stanford_bunny(); pc = mesh_to_point_cloud(b, 20000, seed=0); show_geometries(b, pc, window_name='Bunny mesh + sampled points', wireframe=True)"
```

![Bunny mesh with sampled point cloud overlay](docs/images/bunny.png)

The colored dots are the sampled surface points (default Z-axis colormap); the gray wireframe is the bunny mesh.

## Project layout

```text
├── README.md
├── Plan.md
├── pyproject.toml
├── uv.lock
├── .gitignore
├── docs/
│   └── images/                  # screenshots used in this README
└── src/
    ├── threed_viz/
    │   ├── geometry/
    │   ├── representations/
    │   └── viz/
    ├── examples/
    ├── tests/
    └── data/                    # gitignored downloads (e.g. bunny.ply)
```
