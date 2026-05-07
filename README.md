# 3D Representation Visualizer

Educational Python demos that show **the same 3D object** in multiple representations: **mesh**, **point cloud**, **voxel grid**, **signed distance field (SDF)**, and **Gaussian mixtures**, with room to grow toward simple **radiance-field** style visualization later.

## Goals

- Compare how geometry is stored and visualized across representations.
- Keep dependencies practical for teaching: NumPy, Matplotlib, Plotly, Trimesh, Open3D; optional PyTorch for learned SDFs.

## Features (roadmap)

| Representation      | Status |
|---------------------|--------|
| Triangle mesh       | Planned |
| Point cloud         | Planned |
| Voxel occupancy     | Planned |
| SDF (analytic / grid) | Planned |
| Gaussian blobs      | Planned |
| Radiance field      | Later   |

## Requirements

- Python **3.11+** (see `requires-python` in `pyproject.toml`)
- [uv](https://docs.astral.sh/uv/getting-started/installation/) — install once per machine for environments and dependency management

## Project setup (`uv`)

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

## Quick start (after `src/examples` exists)

From the repository root:

```bash
uv sync
uv run python src/examples/run_all.py --shape sphere --repr sdf --backend plotly
```

Without activating the venv, with an explicit interpreter (Windows; on Unix use `.venv/bin/python`):

```bash
uv run --python .venv\Scripts\python.exe python src/examples/run_all.py --shape sphere --repr sdf --backend plotly
```

## Project layout

```text
├── README.md
├── Plan.md
├── pyproject.toml
├── uv.lock
├── .gitignore
└── src/
    ├── threed_viz/
    │   ├── geometry/
    │   ├── representations/
    │   └── viz/
    ├── examples/
    ├── tests/
    └── data/                    # gitignored downloads (e.g. bunny.ply)
```
