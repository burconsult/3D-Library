# Measure draws and culling

Replay the same route on the target device. Record backend, physical buffer dimensions, active passes and refresh rate. Separate first-load stalls from warmed frame intervals. Capture a median and a slow percentile over a fixed interval. A 60 Hz display has about 16.7 ms per refresh. CPU time around a render call measures submission and any stalls, leaving asynchronous GPU work unaccounted for.

With Three.js `WebGLRenderer`, disable `renderer.info.autoReset` temporarily, sample the counters after all passes and reset once each frame. Restore the previous policy. Count reflected and shadow views too. Use supported GPU timings to confirm a suspected GPU bottleneck.

| Change one variable | If this helps, investigate |
| --- | --- |
| Halve each physical dimension | Fragment cost, overdraw and full-screen passes |
| Freeze updates but keep drawing | Simulation, skinning preparation, allocations and matrix work |
| Combine repeated opaque meshes | Draw submission and state changes |
| Remove one secondary view | Duplicate draws, shadows and target bandwidth |

## Try it

Compare individual seat meshes, a single `InstancedMesh` containing all identical seats in a station, then one batch per platform. A station-wide batch can survive culling when only one seat is visible. After matrix edits set `instanceMatrix.needsUpdate` and refresh the bounding sphere or maintain a conservative bound.

## Check

Compare both a full-platform vista and a narrow doorway. Move an instance beyond its original bound. Check visibility in the main camera, shadow and reflection views. Retain the change if the intended frame metric improves without visible popping or unacceptable loss of detail.

## Sources

[WebGLRenderer counters](https://threejs.org/docs/pages/WebGLRenderer.html) · [InstancedMesh bounds](https://threejs.org/docs/pages/InstancedMesh.html) · [WebGL performance practices](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices)
