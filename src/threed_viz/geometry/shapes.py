import trimesh

# Function to create a unit sphere mesh using trimesh.
# Arguments:
#   radius: The radius of the sphere (default 1.0)
#   subdivisions: The number of subdivisions for mesh refinement (default 3)
#   export_path: Path to export the mesh file. If None, the mesh is not exported. Default is "sphere.ply"
# Returns:
#   A trimesh.Trimesh object representing the created sphere.
def unit_sphere_mesh(
    *,
    radius: float = 1.0,
    subdivisions: int = 3,
    export_path: str | None = "sphere.ply",
) -> trimesh.Trimesh:
    mesh = trimesh.creation.icosphere(
        subdivisions=subdivisions,
        radius=radius
    )

    if export_path is not None:
        mesh.export(export_path)

    return mesh


# Function to create a unit torus mesh using trimesh.
# Arguments:
#   major_radius: The major (outer) radius of the torus (default 1.0)
#   minor_radius: The minor (inner) radius of the torus tube (default 0.25)
#   major_sections: Number of segments for the major ring (default 48)
#   minor_sections: Number of segments for the minor ring (default 24)
#   export_path: Path to export the mesh file. If None, the mesh is not exported. Default is "torus.ply"
# Returns:
#   A trimesh.Trimesh object representing the created torus.
def unit_torus_mesh(
    *,
    major_radius: float = 1.0,
    minor_radius: float = 0.25,
    major_sections: int = 48,
    minor_sections: int = 24,
    export_path: str | None = "torus.ply",
) -> trimesh.Trimesh:
    mesh = trimesh.creation.torus(
        major_radius=major_radius,
        minor_radius=minor_radius,
        major_sections=major_sections,
        minor_sections=minor_sections,
    )

    if export_path is not None:
        mesh.export(export_path)

    return mesh


# Example usage: create default sphere and torus, export to files, and print mesh summaries
sphere = unit_sphere_mesh()
torus = unit_torus_mesh()

print(sphere)
print(torus)