# Hand off only the part that benefits from an offline tool

Use a hybrid workflow when a specific piece benefits from sculpting, controlled UVs, native modifiers or an offline solve while the final camera, input or animation belongs in the runtime. A script running inside Blender is still a Blender dependency. Respect any restriction on tools, external assets or intermediate files.

1. Block the whole shot in the delivery renderer. Keep simple placeholder geometry at the final scale and record the nearest view.
2. Define the exchange for one difficult part. Agree on units, axes, origin, pivot, node names, material channels, texture encoding and any separate lightmap index. Keep camera and simulation owned by one side.
3. Export a small representative section and reopen it in the destination. Compare silhouette, normals, UVs and scale before building the rest. Keep native procedural history when future edits depend on it.
4. Cache static results by the inputs that affect them. A new camera path can reuse view-independent diffuse transport. A new skylight opening usually changes that transport. Keep moving shadows, animated foliage and eye-dependent reflections live.

## Try it

An observatory has a cast-iron balustrade, a rotating dome and a detailed mosaic floor. Generate repeated rails and the dome mechanism in code. If a relief panel fails the close pass, sculpt one repeat in Blender and instance its export. If diffuse light is baked, test what happens when the dome opens before committing to an atlas.

## Check

Swap between the placeholder and the exported piece in the same browser shot. Test the reverse side, a hinge rotation and a cold load. Compare the final native and runtime views by component. Document any replacement shader or missing light term. Drop the extra tool when it buys no visible or editing benefit.

[glTF pipeline](https://www.khronos.org/blog/art-pipeline-for-gltf) · [Blender export](../../authoring/gltf-export/guide.md) · [Lightmap checks](../../lighting/lightmap-qa/guide.md)
