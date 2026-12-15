# Bake repeatable lightmaps

Use this when building an offline baker or tracking changes between builds. Start with one room and a small atlas. Save the scene transforms, material inputs, static lights, atlas mapping, sampler version, seed and integration settings with the result. Include these inputs in the cache key. Record which contributions the renderer will supply separately.

1. Assign each static surface unique atlas coverage, including copies of a reused mesh in different lighting. Preserve the vertex remap when chart seams split vertices. Keep the material UVs intact.
2. Rasterize triangles in atlas space. Use a consistent shared-edge rule and barycentric interpolation to reconstruct world position and normals for covered samples. Detect overlapping interiors, degenerate charts and subpixel slivers. Save chart ID and coverage beside the unfiltered lighting.
3. Derive random samples from stable identifiers such as atlas, texel, sample, bounce and dimension. Give each texel one owner and sum its samples in a fixed order. Avoid worker IDs in the sequence. Store linear floats for comparison before compression.
4. Extend valid colours into each chart's own padding. Generate mip levels with chart isolation, limiting the sampled mip range if small charts start mixing.

## Try it

Bake a white partition between a sunlit alcove and a dark corridor. Put the opposing faces on adjacent charts. Compare one worker with several, then open a doorway and rebake.

## Check

With the same executable, inputs and floating-point environment, compare uncompressed texels across worker counts. Across architectures, record numerical error instead of assuming identical bytes. Inspect lower mip levels for light leaking across charts. The doorway change should invalidate cached lighting and brighten part of the corridor.

## Sources

[Afterlight's baked daylight](https://developers.openai.com/blog/building-afterlight-with-astra) · [Godot lightmap UVs](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/using_lightmap_gi.html) · [xatlas mesh parameterization](https://github.com/jpcy/xatlas)
