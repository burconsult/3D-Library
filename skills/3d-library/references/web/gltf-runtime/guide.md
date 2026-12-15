# Load and animate glTF

Inspect the asset’s extension lists, external files and clip names before changing the viewer. A GLB can still refer to external resources. Check the deployed base path, response content and worker or WebAssembly errors when development works but production fails.

Confirm which lighting inputs crossed the export boundary. A punctual sun can be present while a Blender world and indirect solution are absent. Match the exported camera, check lighting units and enable shadow casting and receiving on the relevant nodes before judging materials.

Configure the matching Three.js `GLTFLoader` before `loadAsync`. Prefer decoder files shipped with the project. Reuse decoder instances across loads.

| Asset encoding | Loader connection |
| --- | --- |
| Draco geometry | Set the decoder path on `DRACOLoader` and attach via `setDRACOLoader`. |
| Meshopt geometry | Pass the matching decoder to `setMeshoptDecoder`. |
| Basis Universal in KTX2 | Set the transcoder path, call `detectSupport(renderer)` on `KTX2Loader` with the initialized renderer and attach via `setKTX2Loader`. |

Put `gltf.scene` inside a placement group to preserve authored pivots and track paths. For independent skinned copies, clone a root containing mesh and bones via `SkeletonUtils.clone`. Geometry and materials remain shared. Clone the material before varying just one copy.

Use an `AnimationMixer` per independently timed root. Choose a named clip, call `clipAction(clip).play()` and advance the mixer once per frame in seconds. Stop actions before uncaching a retired root.

## Try it

Load two animated cranes from one GLB. Play the named lift clip on one, pause it halfway, then start the other. Recolour only the second cab.

## Check

Both rigs stay attached and advance independently. Removing either crane leaves the survivor intact. Check the deployed URL with an empty cache and test a missing decoder. Show a recoverable asset error with the failed path in diagnostics.

## Sources

[GLTFLoader](https://threejs.org/docs/pages/GLTFLoader.html) · [KTX2Loader](https://threejs.org/docs/pages/KTX2Loader.html) · [SkeletonUtils](https://threejs.org/docs/pages/module-SkeletonUtils.html) · [AnimationMixer](https://threejs.org/docs/pages/AnimationMixer.html)
