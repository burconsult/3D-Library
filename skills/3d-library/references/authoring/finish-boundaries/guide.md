# Change only the exposed side of a surface

Resolve the intended space, elevation interval and visible material layer. A room label helps locate the work. Determine the boundary from the actual wall, floor or lining and its openings. An edit can stop at the room boundary while the renderer keeps adjacent spaces for light, reflections and sightlines.

1. Identify the exposed side using geometric normals, host relationships and short visibility tests. Account for mirrored transforms. Separate the front, return, back and any independent trim. Scope changes on shared materials to the intended faces or instance.
2. Intersect the face with the region in an appropriate local plane, preserving holes. A triangle can span a notch with all vertices inside, or cover the target with all vertices outside. A bounding box or centroid test is only a broad filter.
3. For partial coverage, use a reversible material mask or split a derived mesh when the target requires explicit geometry. Interpolate corner attributes on the original triangle, preserving discontinuities across seams and mappings back to the source. Keep the original coordinates outside the change.

## Try it

Paint one side of a folding exhibition wall below a rail. The wall turns around an alcove, contains a glazed opening and shares a material with the next bay. Let the paint wrap into the reveal only up to the frame. Leave the hinge, opposite side and glass untouched.

## Check

Display an unlit selection mask from both sides. Compare changed area against the clipped target, using the union of overlapping regions. Check retained area, UV continuity and assignments on protected pieces. Reopen and inspect the frame edge at grazing incidence.

[Planar regions with holes](https://doc.cgal.org/latest/Boolean_set_operations_2/index.html) · [Barycentric interpolation](https://pbr-book.org/4ed/Shapes/Triangle_Meshes) · [IFC space boundaries](https://docs.ifcopenshell.org/autoapi/ifcopenshell/api/boundary/index.html)
