# Bring a measured building or assembly into a renderer

Keep the original STEP, IFC or design model as the measurement source. Record file units, site origin, axis convention, storey references and an independent known length. Decide which objects need selection, visibility switches or metadata. Preserve a table mapping the source identifier and instance path to the render node or batch range.

For IFC, inspect whether output vertices are local with a placement matrix or already in world space. Apply the placement once. Verify openings against host walls. For survey coordinates, subtract a documented nearby origin in high precision before conversion to GPU floats. Retain the reverse transform for picked points. Keep private metadata out of public assets unless requested.

For curved boundary representations, compare linear and angular tessellation tolerances at the closest approved view. For a circular section with radius `r` and `n` equal segments, chord error at the midpoint is `r × (1 − cos(π/n))`. Relate that to the projected pixel size. Allow different tolerances for large sweeps and small fittings.

## Try it

Import one floor with two instances of a window and a stair opening. Compare wall thickness and the clear opening against the plan. Select each window separately even if both share one mesh. Return a picked sill point to survey coordinates.

## Check

Test a rotated placement, a mirrored instance, a storey above the origin and a distant site. Confirm orientation, face winding, openings, section cuts and IDs after batching. Report tessellation error separately from source measurement uncertainty.

[IfcOpenShell geometry processing](https://docs.ifcopenshell.org/ifcopenshell-python/geometry_processing.html) · [Open CASCADE tessellation](https://dev.opencascade.org/doc/refman/html/class_b_rep_mesh___incremental_mesh.html)
