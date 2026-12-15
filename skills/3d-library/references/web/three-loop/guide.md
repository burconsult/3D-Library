# Three.js scene lifetime

Find the owner of the canvas, renderer and frame loop before adding a scene. Keep one loop per renderer. In an existing app, attach and remove a scene group inside that lifecycle. Keep Three.js core and addons on the same revision.

Use `renderer.setAnimationLoop` for continuous motion. Convert elapsed milliseconds to seconds once. Reset the previous timestamp after a long pause so a hidden tab cannot advance the animation by minutes. For a still viewer, schedule a frame on load, controls changes, resize and material edits. Keep requesting frames only while motion continues.

Size the canvas through CSS. Observe the container, skip zero-sized views and set the chosen pixel ratio once per change. Pass logical dimensions to `renderer.setSize(width, height, false)`. Update the perspective camera aspect and projection matrix. Resize dependent targets to their intended physical dimensions.

Track ownership when allocating resources. On teardown stop the owned loop, disconnect observers and controls, release listeners and ignore late async results. Detach the scene group. Dispose unique geometries, materials, textures and render targets when the final consumer leaves. Dispose the renderer only if retiring its canvas.

## Try it

Dock a product preview beside a collapsible panel. At 480 × 320 CSS pixels and ratio 2, inspect a 960 × 640 drawing buffer. Collapse and reopen the panel without resizing the browser.

## Check

A sphere stays circular. After several mount cycles one interaction produces one update. GPU resource counts stabilize after warmup, even if internal caches remain. Navigate away during load and verify the old asset cannot reappear.

## Sources

[Three.js WebGLRenderer sizing and loop](https://threejs.org/docs/pages/WebGLRenderer.html) · [Renderer lifecycle](https://threejs.org/docs/pages/Renderer.html) · [Texture disposal](https://threejs.org/docs/pages/Texture.html)
