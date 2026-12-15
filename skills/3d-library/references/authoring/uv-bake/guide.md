# UV layout and tangent normal baking

Use a projection bake to preserve fine surface relief on a simpler mesh. Keep features that change the outline in geometry. Preserve the high resolution source and finalize the receiver’s triangulation, shading normals and UV set before baking.

- Place seams along natural splits and sharp shading breaks. Use a numbered checker to expose reversed patches, stretching and changes in texel density. Give surfaces that receive different details unique UV space, even if their base colours repeat.
- Pack for the smallest mip level that matters. An 8 px border along one island at 2048 px becomes roughly 1 px at 256 px. Allow room for both borders between islands and check the actual filtered result.
- In Cycles select the source and make the receiver active. In each receiving material select the destination Image Texture node and make it active. Choose Selected to Active and tangent-space normals. Limit ray distance to avoid capturing adjacent parts, or shape a cage from a matching copy of the receiver with identical face order.
- Save the baked image. Read it as Non-Color through a tangent-space Normal Map node using the same UV set.

## Try it

Bake raised lettering onto a flat metal plate. Isolate the plate from nearby fasteners. Compare the raised source and the baked version under a light moving across the lettering from opposite sides.

## Check

Check for missing strokes, imprints from other pieces and seams at a distance. If embossing appears recessed, check the normal convention, tangent basis and UV selection in the destination renderer. Confirm the texture reloads after reopening the file.

[Blender UV editing](https://docs.blender.org/manual/en/5.3/modeling/meshes/uv/editing.html) · [Cycles bake targets and projection](https://docs.blender.org/manual/en/5.3/render/cycles/baking.html)
