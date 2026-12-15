# WebGL 2 and GLSL debugging

Identify who builds the final shader source. Raw WebGL 2 with GLSL ES 3.00 needs `#version 300 es` first, fragment float precision, matching vertex outputs and fragment inputs, and an explicit fragment output. For Three.js `ShaderMaterial`, let `glslVersion: THREE.GLSL3` supply the version and check injected declarations before adding any. `RawShaderMaterial` leaves built-in uniforms and attributes to the author.

For a blank frame, inspect compile and link diagnostics with the generated source. Draw a solid triangle first. If it fails, verify the active framebuffer, viewport, vertex array, index type, winding and depth state. Then output UVs, normals and sampled data separately before restoring lighting. In a raw pass, set the viewport after switching framebuffers.

Keep positions, normals and light vectors in a shared space. For nonuniform scale use the inverse transpose of the relevant linear transform for normals. Normalize interpolated normals in the fragment stage. For animated effects, update uniform values in place. If modifying Three.js shaders via `onBeforeCompile`, include structural variants in `customProgramCacheKey`.

## Try it

Diagnose a sliding spot on a stretched vase. Visualize view-space normals as `0.5 * normalize(vNormal) + 0.5`. Transform the light direction into the same space, then rotate the camera while holding the vase and light fixed.

## Check

The diffuse patch stays on the same side of the vase while a view-dependent highlight travels. Repeat under nonuniform scale and with a second material variant drawn first to expose cache collisions.

## Sources

[GLSL ES 3.00 changes](https://webgl2fundamentals.org/webgl/lessons/webgl1-to-webgl2.html) · [ShaderMaterial](https://threejs.org/docs/pages/ShaderMaterial.html) · [RawShaderMaterial](https://threejs.org/docs/pages/RawShaderMaterial.html) · [Material callbacks](https://threejs.org/docs/pages/Material.html)
