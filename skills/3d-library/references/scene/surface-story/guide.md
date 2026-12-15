# Place wear and clutter where it makes sense

Separate silhouette-changing damage, shading detail and marks visible only at close range. Start with large events. A blocked drain creates a low wet band, a leak leaves a vertical stain, feet polish the centre of a step. Derive masks from features such as sill position, water level, slope, contact, access or shelter. Break up the boundaries at two scales. Reuse the underlying cause across related materials while varying their response.

For scattered geometry, keep a few hand-placed anchor objects. Sample clusters around those anchors with a stable seed derived from cell and object identity. Reject overlap, unsupported pieces, clearance zones and active parts. Rotate around the contact normal and sink by a material-appropriate amount. Split batches by visibility region. Give large pieces collision or shadow duties when they affect play or illumination. Fade tiny details into a matching distant surface.

## Try it

A broken flowerpot has two large curved halves, most fragments close to the impact and finer chips down a shallow slope. Paint a lighter band where the pot had sheltered the sill. Keep the route past the door clear. Make the pattern stable if a neighbouring room is added.

## Check

Inspect at grazing angle for floating pieces, along the length of a wall for repeated stains and in reverse for missing backs. Cross a batch boundary slowly while watching shadows and reflections. Compare fragment coverage and frame time before and after the last detail pass.

[Afterlight’s environment work](https://developers.openai.com/blog/building-afterlight-with-astra) · [Instanced geometry](https://threejs.org/docs/pages/InstancedMesh.html) · [Levels of detail](https://threejs.org/docs/pages/LOD.html)
