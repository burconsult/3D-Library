# Understand a glTF before changing it

From the skill directory, point the [offline inspector](../../../scripts/inspect_gltf.py) at a local glTF 2.0 file. It reads up to 16 MiB of JSON, checks GLB container framing and skips binary chunks. It never fetches a URI or runs content from the asset. Names and extension strings in the report are data supplied by the file.

```sh
python3 -B scripts/inspect_gltf.py "/path/to/model.glb"
```

- `file_bytes` excludes sidecars. `external_uris` counts core buffer and image references other than data URIs. Investigate references before treating a file as portable.
- `mesh_definitions` counts each declared mesh once, including unused meshes. `node_mesh_references` counts every mesh-bearing node once across the file. Neither expands GPU instances, tests visibility or accounts for extra passes. Triangle totals use declared accessor counts, including degenerate triangles.
- Compare the names of attachments and clips with the application’s bindings. The UV list is the union of attributes. A mesh without UVs can still work with constant factors or a procedural material. Check required extensions against the loader first.

## Try it

Inspect the [courtyard export](../../lighting/hybrid-gi/guide.md). Expect untextured materials and a directional light. A UV warning here is useful before planning a textured label. It does not require re-exporting a flat-colour vase.

## Check

Use a local [Khronos validator](https://github.com/KhronosGroup/glTF-Validator) for conformance. Load the intended scene with its actual decoders, measure a known dimension after transforms and test playback. An inventory cannot detect invalid binary values, missing files or broken pivots.

[glTF specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) · [Instancing extension](https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Vendor/EXT_mesh_gpu_instancing/README.md) · [Khronos samples and individual asset licences](https://github.com/KhronosGroup/glTF-Sample-Assets)
