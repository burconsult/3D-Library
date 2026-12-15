# Diagnose a blank or opaque window

Trace the complete line of sight. A pane may be transparent while a second panel, uncut wall, blind, exterior proxy or back-facing reveal blocks the opening. Inspect a section through the frame. List intersections in depth order, including the next surface behind the glass. Check separate meshes, linked instances, material slots and visibility in primary and shadow rays.

Place a striped test card beyond the opening. Compare the full material, a temporarily hidden pane and a neutral diagnostic that preserves transmission. A clay override that turns every surface opaque makes this test misleading. If the card appears only with the pane hidden, inspect the actual destination material. Distinguish alpha coverage, physical transmission, roughness, thickness and absorption. A transmission value of zero by itself says little about an imported material using alpha blending.

## Try it

A glazed gallery wall looks white in the viewer. Hold exposure fixed, darken the test card and rotate the camera. If the card is still missing with the pane hidden, inspect geometry and camera clipping. If the card is present but washed out, bypass bloom and inspect linear values before repainting the glass. For stacked transmissive layers, test each layer separately and then together on the chosen renderer.

## Check

Look through both sides at face-on and grazing angles. Inspect the frame corners, daylight on the interior floor and reflected surroundings. Restore the original exterior and check a darker lighting state. Keep a visible discrepancy if the runtime approximates multiple layers and report the limitation.

[Three.js transparency](https://threejs.org/manual/pages/transparency.html) · [Physical material](https://threejs.org/docs/pages/MeshPhysicalMaterial.html) · [glTF transmission](https://github.com/KhronosGroup/glTF/tree/main/extensions/2.0/Khronos/KHR_materials_transmission)
