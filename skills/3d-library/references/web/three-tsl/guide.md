# Three.js WebGPU and TSL

Separate the renderer class from the selected graphics backend. A project using custom GLSL, `onBeforeCompile` or `EffectComposer` can keep `WebGLRenderer`. To migrate, inventory those dependencies, including helper libraries, and prove the hardest effect in isolation first. The WebGL 2 backend of `WebGPURenderer` still uses the node material pipeline. It cannot run those old hooks unchanged.

Check the installed Three.js revision and its exports. For the node pipeline use `three/webgpu` for the renderer and node materials and `three/tsl` for shader expressions. Await `renderer.init()` before manual rendering or backend-specific capability checks. Handle a failed initialization separately from a failed asset load.

Start with the closest built-in node material. Override the narrowest relevant input such as `colorNode` or `roughnessNode`. A full `fragmentNode` replacement takes over the built-in fragment logic. Build the graph once. Keep animated parameters as uniforms and update values. Distinguish a JavaScript branch that chooses which nodes to build from a shader condition evaluated per pixel.

## Try it

Vary a glazed mug’s roughness using a wear mask while preserving its original diffuse map and lighting. First output the mask as greyscale. Then use it to interpolate between polished and scuffed roughness values.

## Check

Record the actual initialized backend. Compare the same view on WebGPU and, when supporting it, with `forceWebGL: true`. Verify the mask, highlights and post effects on each. Give features needing unavailable compute or storage a tested simpler path or communicate the requirement.

## Sources

[WebGPURenderer](https://threejs.org/docs/pages/WebGPURenderer.html) · [Renderer initialization](https://threejs.org/docs/pages/Renderer.html) · [Three.js Shading Language](https://github.com/mrdoob/three.js/wiki/Three.js-Shading-Language) · [NodeMaterial inputs](https://threejs.org/docs/pages/NodeMaterial.html)
