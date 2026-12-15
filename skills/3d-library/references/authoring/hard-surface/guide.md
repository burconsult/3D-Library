# Hard surfaces and edge highlights

For a manufactured object, identify the pieces that separate, rotate or nest. Keep those parts distinct. Build the main profile to scale and inspect its silhouette before adding cutouts. Reserve geometry for openings, part boundaries, visible curvature and highlights that must travel along a rim.

- Inspect local scale before setting a bevel distance. Nonuniform scaling can make parallel treatments look different across axes. On a new isolated mesh, apply scale before sizing the bevel. For shared, rigged or animated objects, test on an independent copy first.
- For a through-hole, extend a closed cutter beyond both faces. Check for narrow slivers near the outside edge. Place the Boolean before Bevel when the cut should have a rounded lip. Limit the bevel to the intended edges and inspect overlap clamping near small cuts.
- Use enough segments to hold the curve in the closest shot. Inspect flat panels for bent reflections. Check winding and triangulation before adjusting smooth shading or custom normals.

## Try it

Model a 160 mm wide radio enclosure with a removable grille. Give the case a broad edge roll and the grille a finer rim. Start with one vent and one corner. Sweep a long rectangular light across both before repeating the vent.

## Check

View the grille from behind with backface culling, then inspect the triangulated mesh in grazing light. Look for sealed vents, abrupt highlight narrowing and diagonals crossing flat panels. Move the grille away once to confirm that it separates cleanly.

[Applying transforms](https://docs.blender.org/manual/en/latest/scene_layout/object/editing/apply.html) · [Boolean operations](https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/booleans.html) · [Bevel options](https://docs.blender.org/manual/en/5.3/modeling/modifiers/generate/bevel.html)
