# Find the first broken stage

Save the camera and reproduce one failure before changing values. Work through the smallest useful probes. Preserve a working route back to the original material and render state.

| Symptom | Isolating test | Follow the result |
| --- | --- | --- |
| Empty frame | Draw a clear colour, then an unlit triangle independent of the model | Check canvas size, target, viewport, submission and presentation. |
| Model absent | Log finite world bounds, project the centre and render a helper at the centre | Check units, transform chain, camera near/far, layers and culling bounds. |
| Only some faces vanish | Display face orientation, temporarily show both sides | Check negative determinant transforms, winding and culling in every pass. |
| Black metal | Compare unlit colour, a diffuse grey override and a reflective sphere | Check environment and lighting before repainting textures. |
| White haze | Inspect a linear ramp before and after each output pass | Check exposure, colour conversion, premultiplied alpha and tone mapping. |
| Squares or stripes on a surface | Hide the adjacent slab and vary near distance | Separate coincident geometry and improve depth precision. |
| Sorting changes on orbit | Draw transparent shells one at a time | Choose cutout, coverage or controlled layering as the material requires. |

## Try it

A floor reflection breaks apart when the camera drops. Replay the low view without post-processing. Inspect the reflection target directly. If it is continuous, hide the substrate and examine the depth pass at the finished surface. If it is already broken, inspect reflected visibility and clipping.

## Check

Remove temporary overrides. Repeat the original view, an oblique view and the opposite approach. Check the main, depth and shadow passes together. Keep the least invasive correction that explains all observations.

[Rendering limits and depth precision](https://docs.godotengine.org/en/stable/tutorials/3d/3d_rendering_limitations.html) · [Three.js transparency](https://threejs.org/manual/pages/transparency.html) · [World bounds](https://threejs.org/docs/pages/Box3.html)
