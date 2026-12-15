# Move a C++ geometry kernel to WebAssembly

Use a browser bridge when a tested native kernel needs to respond to edits at runtime. For fixed meshes or baked maps, first measure the cost of shipping the finished data. Compare download, startup, copying and upload time alongside the kernel itself.

Keep the boundary coarse. Export one batch operation through a C-compatible interface and list the entry points required at link time. Specify byte offsets, element counts, index width, stride, alignment, return status and who releases each allocation. Check count and stride against capacity before multiplying. Keep C++ exceptions inside the native boundary.

For Emscripten's modularized factory, await initialization before calling the exports. Allocate input storage, populate it using a current heap view, run the kernel, then reacquire heap views after calls that could grow memory. Growth can invalidate cached views. A separate hazard arises if the native container reallocates its own storage. Fetch the new pointer and length too. Copy outputs retained by the renderer before freeing or reusing their storage, or explicitly keep the owner alive.

## Try it

Generate a row of arches from a batched list of widths and radii. Return packed positions and triangle indices. Repeat with a large batch that forces growth in a test build. Discard stale worker responses using an edit revision.

## Check

Compare bounds, winding and index ranges against the native result. Render the first arch after processing the second batch. Verify it stayed intact. Exercise empty and oversize requests, cancellation and repeated rebuilds. Track live allocations separately from the heap's high-water mark.

## Sources

[Emscripten C++ and JavaScript interop](https://emscripten.org/docs/porting/connecting_cpp_and_javascript/Interacting-with-code.html) · [Module initialization](https://emscripten.org/docs/compiling/Modularized-Output.html)
