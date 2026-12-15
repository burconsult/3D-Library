# Reduce a model’s cost without breaking the viewer

Keep the editable original and one known-good export. List which names, material slots, extras, pivots, variants, morphs, joints and animation clips are application interfaces. A visually identical static export can still break them.

| Measured constraint | Targeted trial | Check |
| --- | --- | --- |
| Large downloads | Remove unused data or try mesh compression with a supported decoder | Cold transfer, decode, worker startup and first visible frame |
| Texture memory | Reduce dimensions by projected footprint or test KTX2 with a supported transcode path | Actual compressed GPU format, alpha edges, normal detail |
| Too many submissions | Merge truly static neighbours or instance a repeated part | Selection IDs, culling, material variants and shadow draws |
| Distant geometry | Simplify a copy, preserving seams and boundaries | Silhouette, skinning and transitions in motion |

A 4096² RGBA8 texture is 64 MiB at the base level and about 85.3 MiB with a full mip chain. A small JPEG can still decode to this footprint. A half-width and half-height copy cuts that footprint by roughly four.

## Try it

A configurable lamp needs a named swivel. Record a side view and a mid-rotation pose. Try texture resizing first, then geometry compression separately. With [glTF Transform](https://gltf-transform.dev/cli) or [gltfpack](https://github.com/zeux/meshoptimizer/tree/master/gltf), examine version-specific defaults for node removal, merging, quantization and material deduplication before processing a copy.

## Check

Compare cold-load timings and bytes on the same device. Diff [metadata](../inventory/guide.md), validate the output, replay every binding and switch the finish on just one part. Test decoder availability on the deployed path. Retain the smallest change that meets the real budget.

[Texture memory](https://threejs.org/manual/pages/textures.html) · [KTX2 in glTF](https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_texture_basisu/README.md)
