from __future__ import annotations

import tarfile
from pathlib import Path
from urllib.request import urlretrieve

import trimesh

from threed_viz.geometry.loaders import load_mesh


SRC_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_BUNNY_CACHE_PATH = SRC_ROOT / "data" / "bunny.ply"

BUNNY_ARCHIVE_URL = "https://graphics.stanford.edu/pub/3Dscanrep/bunny.tar.gz"
BUNNY_MESH_IN_ARCHIVE = "bunny/reconstruction/bun_zipper.ply"


def ensure_bunny_mesh(
    cache_path: str | Path | None = None,
    *,
    force_download: bool = False,
) -> Path:
    """Ensure the Stanford Bunny triangle mesh exists locally.

    Downloads the official Stanford Bunny archive once, extracts the commonly
    used reconstructed mesh `bun_zipper.ply`, and caches it as `bunny.ply`.

    Source:
        Stanford Bunny, Stanford 3D Scanning Repository:
        https://graphics.stanford.edu/data/3Dscanrep/
        Archive:
        https://graphics.stanford.edu/software/scanview/models/bunny.tar.gz

    License / attribution:
        The Stanford Bunny is a standard research/test model from the Stanford
        3D Scanning Repository. Keep attribution to the original Stanford source
        and check the source terms before redistributing the mesh.

    Args:
        cache_path: Local path where the final bunny.ply should be stored.
            Defaults to PROJECT_ROOT / "data" / "bunny.ply".
        force_download: If True, redownloads and re-extracts even if the cached
            bunny.ply already exists.

    Returns:
        Path to the local cached bunny.ply triangle mesh.

    Raises:
        RuntimeError: If the archive download or extraction fails.
        FileNotFoundError: If the expected mesh file is not found in the archive.
    """
    path = (
        Path(cache_path).expanduser().resolve()
        if cache_path is not None
        else DEFAULT_BUNNY_CACHE_PATH
    )

    if path.exists() and not force_download:
        return path

    path.parent.mkdir(parents=True, exist_ok=True)

    archive_path = path.parent / "bunny.tar.gz"
    extract_dir = path.parent / "_bunny_extract"

    urlretrieve(BUNNY_ARCHIVE_URL, archive_path)

    if not archive_path.exists() or archive_path.stat().st_size == 0:
        raise RuntimeError(f"Failed to download Stanford Bunny archive to: {archive_path}")

    extract_dir.mkdir(parents=True, exist_ok=True)

    with tarfile.open(archive_path, "r:gz") as tar:
        tar.extractall(extract_dir)

    extracted_mesh_path = extract_dir / BUNNY_MESH_IN_ARCHIVE

    if not extracted_mesh_path.exists():
        raise FileNotFoundError(
            f"Expected Bunny mesh not found after extraction: {extracted_mesh_path}"
        )

    path.write_bytes(extracted_mesh_path.read_bytes())

    if not path.exists() or path.stat().st_size == 0:
        raise RuntimeError(f"Failed to cache Stanford Bunny mesh to: {path}")

    return path


def load_stanford_bunny(
    *,
    cache_path: str | Path | None = None,
    force_download: bool = False,
    **load_mesh_kwargs,
) -> trimesh.Trimesh:
    """Load the Stanford Bunny mesh as a trimesh.Trimesh.

    This function ensures the Bunny PLY triangle mesh exists locally, then loads
    it using the project's generic `load_mesh` function.

    Args:
        cache_path: Optional local path for the cached bunny.ply.
        force_download: If True, redownloads and re-extracts the Bunny mesh.
        **load_mesh_kwargs: Extra keyword arguments passed to `load_mesh`.

    Returns:
        The Stanford Bunny mesh as a trimesh.Trimesh.
    """
    bunny_path = ensure_bunny_mesh(
        cache_path=cache_path,
        force_download=force_download,
    )

    return load_mesh(bunny_path, **load_mesh_kwargs)