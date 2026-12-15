# WGSL compute and buffer layout

Write a byte layout before uploading data. For a storage array of particles with `position: vec3f`, `age: f32` and `velocity: vec3f`, the offsets are 0, 12 and 16 bytes. The element stride is 32 bytes, including trailing padding. A standalone array of `vec3f` has stride 16. Check uniform address-space rules separately. Dynamic binding offsets must also respect the device’s alignment limits.

Bind matching group indices, access modes and usages. For 1D work, dispatch `ceil(count / workgroupSize)` groups. Guard every out-of-range invocation. With a workgroup barrier, keep all invocations participating in uniform control flow. Use neutral values for inactive lanes and guard final writes. A workgroup barrier cannot coordinate separate groups. Split dependent global phases into successive dispatches.

For a neighbour-dependent simulation, read an immutable previous state and write a separate next state, then swap. Render from the output with appropriate usages. For diagnostics, copy from a `COPY_SRC` result to a `MAP_READ | COPY_DST` staging buffer. Submit, await `mapAsync`, copy the mapped bytes and unmap. Keep readback out of the routine frame loop.

## Try it

Update 65 particles with 64 lanes per group. Use two workgroups. Set particle 64’s velocity to a unique value and reserve a sentinel record after the active range. Pass the logical count separately from capacity.

## Check

Compare one and two steps against a CPU reference with a stated float tolerance. Verify record 64 changed exactly once per step and the sentinel remained untouched. Repeat for counts 0, 1, 63 and 64. Skip empty dispatches.

## Sources

[WGSL layout and uniformity](https://www.w3.org/TR/WGSL/) · [Dispatch dimensions](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder/dispatchWorkgroups) · [Staging buffer mapping](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/mapAsync)
