# Vulkan and Metal frame dependencies

Choose a backend around the target devices, existing shaders and required features. Metal fits an Apple-specific renderer. A Vulkan project targeting Apple hardware can evaluate MoltenVK against its required feature set and formats. Test the most demanding pass before committing to a port. A cross-platform engine such as Filament can handle common rendering needs when direct control over synchronization adds little.

For a race or stall, draw a table of resource ranges, producers, consumers, queues and the earliest safe reuse point. Track two questions separately. Can the next GPU operation observe the write? Can the CPU overwrite or release that resource yet?

## Try it

Let compute write a compacted list of vertex indices for visible triangles consumed by an indexed draw.

- With Vulkan synchronization2 on one queue, order the compute shader write before index input with index read access. If compute also writes draw arguments, include the indirect command read at the draw indirect stage. Across queues, use semaphore dependencies and handle ownership transfers for exclusive resources crossing queue families.
- With Metal, check which resource hazards the selected queue and tracking mode cover. Add the appropriate synchronization for untracked access. Rotate CPU-updated buffers through frame slots and release each slot on completion of its final GPU use.

## Check

Stamp a different identifier into each frame's data and compare the expected draw count with a CPU reference on a small scene. Stress resize and rapid camera motion with multiple frames in flight. Run API validation and inspect a capture. If serializing all work cures flicker, narrow the missing dependency before removing the diagnostic wait.

## Sources

[Khronos synchronization examples](https://docs.vulkan.org/guide/latest/synchronization_examples.html) · [Metal resource hazards](https://developer.apple.com/documentation/metal/resource-synchronization) · [CPU and GPU work](https://developer.apple.com/documentation/metal/synchronizing-cpu-and-gpu-work) · [MoltenVK](https://github.com/KhronosGroup/MoltenVK) · [Filament](https://github.com/google/filament)
