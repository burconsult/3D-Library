# 3D Library

[Space and movement](#space-and-movement) · [Blender and modelling](#blender-and-modelling) · [Asset pipelines](#asset-pipelines) · [Materials and lighting](#materials-and-lighting) · [Three.js and the browser GPU](#threejs-and-the-browser-gpu) · [C++ and native rendering](#c-and-native-rendering) · [Debugging and verification](#debugging-and-verification)

Pick the first unresolved decision. Each guide includes a small trial, an observable check and technical sources. The examples use different tools intentionally. Keep the project's renderer and working assets unless the task calls for a change.

- **A walkable building** starts with the sightlines and dimensions. Prove collision before scattering detail. Resolve what can move before baking.
- **An existing product model** starts with the file inventory. Check pivots, materials and the nearest view before compression.
- **A visual defect** starts with a reproducible frame. Isolate the first wrong pass before changing the implementation.

## Space and movement

| Guide | Use it to |
| --- | --- |
| [Reference to blockout](references/scene/blockout/guide.md) | Build from a photo or plan. Resolve scale and the reverse view. |
| [Camera fit and orbit](references/scene/framing/guide.md) | Keep a product in frame through rotation, resize and reset. |
| [Walk and collide](references/scene/navigation/guide.md) | Handle stairs, stopped footsteps and handoffs between camera modes. |
| [Spatial sound](references/scene/spatial-audio/guide.md) | Place sources behind openings and blend the room response. |
| [Wear and scatter](references/scene/surface-story/guide.md) | Place damage, dirt and fragments using the building’s history. |

## Blender and modelling

| Guide | Use it to |
| --- | --- |
| [Modular buildings](references/authoring/modular-building/guide.md) | Build repeatable walls, corners, openings and storeys. |
| [Hard surfaces](references/authoring/hard-surface/guide.md) | Control bevels, cuts and normals on machined or manufactured parts. |
| [Organic forms](references/authoring/organic-model/guide.md) | Keep proportions through sculpting and retopology. |
| [UVs and normal maps](references/authoring/uv-bake/guide.md) | Transfer high-detail relief to a lighter mesh. |
| [Geometry Nodes](references/authoring/geometry-nodes/guide.md) | Scatter instances predictably across changing geometry. |
| [Rigging and animation](references/authoring/rig-animation/guide.md) | Inspect weights, attachments and contact through a looping pose. |
| [Blender Python](references/authoring/blender-python/guide.md) | Automate work with bpy in a separate background process. |
| [Cycles or EEVEE](references/authoring/cycles-eevee/guide.md) | Choose a renderer for a shot and separate noise from scene errors. |
| [Blender to GLB](references/authoring/gltf-export/guide.md) | Preserve pivots, clips, scale and material channels on export. |

## Asset pipelines

| Guide | Use it to |
| --- | --- |
| [Inspect glTF or GLB](references/pipeline/inventory/guide.md) | Read local metadata, external references and required extensions. |
| [Optimize a delivery copy](references/pipeline/delivery/guide.md) | Reduce transfer, memory or draws while preserving application bindings. |
| [CAD and BIM](references/pipeline/cad-bim/guide.md) | Tessellate STEP or IFC, handle survey coordinates and preserve IDs. |
| [Photogrammetry and splats](references/pipeline/reconstruction/guide.md) | Choose a capture method for editable surfaces or a viewable space. |
| [OpenUSD assembly](references/pipeline/usd/guide.md) | Manage reused assets, opinions, variants and runtime exports. |

## Materials and lighting

| Guide | Use it to |
| --- | --- |
| [Hybrid global illumination](references/lighting/hybrid-gi/guide.md) | Split static and moving light. Render the local courtyard comparison. |
| [Physically based materials](references/lighting/pbr/guide.md) | Tune glaze, metal, grout and roughness under moving reflections. |
| [Shadow maps](references/lighting/shadows/guide.md) | Fix detached shadows, acne, crawl and stale casters. |
| [Water and reflections](references/lighting/water/guide.md) | Choose probes, screen-space or planar views. Inspect clipping. |
| [Moving lights and fog](references/lighting/moving-light/guide.md) | Approximate a local bounce and stop light leaking through walls. |
| [Colour and HDR](references/lighting/color/guide.md) | Trace a texture through linear light, tone mapping and display output. |

## Three.js and the browser GPU

| Guide | Use it to |
| --- | --- |
| [Three.js lifecycle](references/web/three-loop/guide.md) | Manage resolution, frame scheduling and teardown. |
| [GLTFLoader and animation](references/web/gltf-runtime/guide.md) | Connect decoders, load assets and animate independent copies. |
| [React Three Fiber](references/web/react-three-fiber/guide.md) | Handle shared resources, React updates and on-demand frames. |
| [Picking and dragging](references/web/picking/guide.md) | Map input to the correct part through nested transforms. |
| [WebGL 2 and GLSL](references/web/webgl-glsl/guide.md) | Isolate a bad shader, attribute or render state. |
| [Three.js WebGPU and TSL](references/web/three-tsl/guide.md) | Port a material and confirm the active backend and fallback. |
| [Raw WebGPU](references/web/webgpu/guide.md) | Configure a pipeline, validate resources and recover from device loss. |
| [WGSL compute](references/web/wgsl-compute/guide.md) | Check buffer alignment, barriers and partial workgroups. |
| [Render targets](references/web/render-targets/guide.md) | Compose offscreen views, post effects and output passes. |
| [Runtime performance](references/web/draw-budget/guide.md) | Measure a route and tune instancing, culling and resolution. |

## C++ and native rendering

| Guide | Use it to |
| --- | --- |
| [C++ scene graph](references/native/cpp-scene/guide.md) | Manage transforms, mirrored objects and GPU resource lifetime. |
| [Desktop OpenGL](references/native/opengl-state/guide.md) | Find the first broken draw or framebuffer state. |
| [Vulkan and Metal](references/native/gpu-sync/guide.md) | Track producer and consumer hazards and safe frame reuse. |
| [Rays and BVHs](references/native/ray-bvh/guide.md) | Compare accelerated visibility queries with brute force. |
| [Path tracing](references/native/path-tracing/guide.md) | Calibrate a C++ integrator against known irradiance values. |
| [Lightmap baker](references/native/lightmap-baker/guide.md) | Generate repeatable UV atlas lighting across worker counts. |
| [WebAssembly](references/native/wasm/guide.md) | Move a native computation across the C++ and JavaScript boundary. |

## Debugging and verification

| Guide | Use it to |
| --- | --- |
| [Bad frame triage](references/checks/bad-frame/guide.md) | Diagnose blank, black, washed-out, disappearing or flickering surfaces. |
| [Route regression](references/checks/replay/guide.md) | Capture an intermittent defect in Playwright and verify the fix. |

[Source notes, GitHub comparisons and local tools](sources.md)
