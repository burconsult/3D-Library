# Find a broken OpenGL draw

Use this for desktop GL when an offscreen pass goes black, a later draw inherits unexpected state or resizing corrupts only part of the image.

1. Record the actual context profile, GL and GLSL versions and relevant extensions. With OpenGL 4.3 or `KHR_debug`, request a debug context where possible, enable debug output and register a callback. Label objects and group commands by pass. Keep the callback to logging. Otherwise isolate errors between small batches of calls. Inspect shader compile and program link logs in both paths.
2. Find the first incorrect attachment. Check `glCheckFramebufferStatus` after creation and resize. Confirm draw buffers, dimensions, sample counts and multisample resolve. Framebuffer completeness alone cannot tell you whether the intended attachment is receiving writes.
3. Trace the draw's program, VAO, index type and byte offset. Verify viewport and scissor in framebuffer pixels, clear masks, winding, depth comparison and write mask, blending and sRGB conversion. Then check sampler uniforms against bound units. Use separate input and output textures for ordinary postprocessing.

## Try it

Follow a half-resolution reflection pass with the main scene. Clear each target a distinct colour, then draw a flat triangle with a known clip-space position. Restore scene geometry before restoring texture reads.

## Check

Toggle reflections, resize to odd dimensions and move between displays. A main pass confined to a corner points to viewport or scissor state. If the clear colour is wrong too, inspect masks and binding first. Repeat with the normal program and verify the output after each pass.

## Sources

[Khronos debug messages](https://wikis.khronos.org/opengl/GLAPI/glDebugMessageCallback) · [Framebuffer status](https://wikis.khronos.org/opengl/GLAPI/glCheckFramebufferStatus) · [OpenGL 4.3 core specification](https://registry.khronos.org/OpenGL/specs/gl/glspec43.core.pdf)
