# Find light leaking between small surfaces

A colour texture can tile across many identical parts. A lightmap usually needs a distinct region for each differently lit surface. Keep material coordinates intact and inspect the exported channel actually read by the shader. Confirm row orientation with an asymmetric test pattern. A channel index can change if unused coordinate sets disappear during export.

Before tracing, rasterize a chart ID and coverage image at the intended lightmap resolution. Check area, overlap, valid interior samples and usable gutters at the mip levels the camera reaches. A mathematically non-overlapping sliver can miss every texel centre. Report affected physical area as well as counts, then inspect visible high-contrast features separately. A tiny rim can matter more than a large hidden panel.

## Try it

Place a thin white rail beside a dark recess. An 8 px gutter at 4096 px shrinks to half a pixel at 256 px. Inspect the rail under unlit base colour, normals alone, direct light and indirect light. If the defect appears only in the last pass, try more chart area, chart-aware dilation or a probe for the small part. Avoid smoothing across unrelated islands.

## Check

Inspect the result close and far, with strong daylight and with the sun disabled. Reopen the export and compare geometry, split normals and all original material UV channels. Verify that bake-only duplicates do not shadow the delivered scene. If chart seams required splitting vertices, compare corresponding corners on each triangle instead of assuming identical indices.

[Lightmap UV layout](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/using_lightmap_gi.html) · [Three.js texture channel](https://threejs.org/docs/pages/Texture.html) · [Bake construction](../../native/lightmap-baker/guide.md)
