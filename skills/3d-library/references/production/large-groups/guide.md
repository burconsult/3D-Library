# Direct a crowd, flock or school

Choose how much individual interaction the shot exposes. For a distant curtain of movement, seeded phases along a few curved flows may be enough. For close avoidance and local reactions, simulate neighbours. Instancing reduces draw submission cost. It does not reduce an all-pairs interaction loop.

Use a grid or spatial hash for local neighbours. For cell width `h` and query radius `r`, examine offsets through `ceil(r/h)` along each axis and filter by actual distance. Read all neighbours from the previous state and write the next state separately. Check dense cells for overflow and bias. Bound acceleration and turning rate so bodies can bank through a turn. Give each body persistent size, reaction delay and gait phase.

Start with a small CPU reference. Move the measured bottleneck to GPU compute when appropriate, keeping positions available for instanced rendering without a round trip. Decide what the fallback does if the device lacks the required feature. A reduced population or a precomputed motion path can be adequate for a fixed camera.

## Try it

A shoal passes beneath a pier as a moving shadow crosses the water. Vary the response by local visibility, distance and reaction time. Make the front react before the back. Let the opening close with uneven edges. Watch for a perfect circular exclusion zone or synchronized flips.

## Check

Scrub through the densest moment from above and in profile. Inspect spacing, velocity alignment, collisions with supports and recovery after the event. Compare simulation and rendering costs separately. Repeat a partial workgroup and test seeking before committing to a long shot.

[Reynolds on flocking](https://www.red3d.com/cwr/boids/) · [Three.js WebGPU birds](https://threejs.org/examples/webgpu_compute_birds.html) · [WGSL dispatch checks](../../web/wgsl-compute/guide.md)
