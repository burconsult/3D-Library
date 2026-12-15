# Render targets and post-processing

Sketch the dependencies of each pass. Record the camera, input textures, output attachment, physical dimensions, clear behaviour, depth use and expected colour range. Allocate reusable targets outside the frame loop. A depth buffer supports depth testing. Add a sampleable depth texture when a later pass actually reads depth.

For a secondary view, save the active render target, viewport, scissor settings and any temporary visibility changes. Hide surfaces sampling the destination texture, draw the secondary view and restore state even on error. For feedback, alternate two targets so a pass never samples the attachment it is writing. Invalidate history after a resize or discontinuous camera cut.

Choose one final draw path. With `WebGLRenderer`, an `EffectComposer` chain usually starts with a scene render, applies linear effects, then uses `OutputPass`. Place effects that explicitly require sRGB afterwards. With `WebGPURenderer`, use the installed revision’s node pipeline, such as `RenderPipeline`, and its output transform. Avoid drawing the main scene a second time over the composed frame.

## Try it

Put a live inspection feed on an in-world monitor. Give its camera the monitor’s aspect ratio. Start at 640 × 360 and exclude the screen from its own feed. Show the target directly in a diagnostic view before sampling it on the mesh.

## Check

A moving object appears once in the feed with no recursive image. The main view retains its viewport after resizing. Bypass optional effects and compare a neutral patch to the direct render. Retire the feed and release its targets and passes.

## Sources

[Three.js RenderTarget](https://threejs.org/docs/pages/RenderTarget.html) · [EffectComposer](https://threejs.org/docs/pages/EffectComposer.html) · [OutputPass](https://threejs.org/docs/pages/OutputPass.html) · [RenderPipeline](https://threejs.org/docs/pages/RenderPipeline.html)
