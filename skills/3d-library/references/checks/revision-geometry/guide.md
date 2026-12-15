# Check geometry after a material edit

An equal triangle count and unchanged outer bounds can conceal a missing face replaced by a duplicate. Compare the triangles of each occurrence in world space. Keep orientation and multiplicity while ignoring face order, cyclic corner shifts and material group boundaries. When triangulation intentionally changes, compare surfaces or sections instead.

## Try it

From the skill directory run the [static GLB comparison](../../../scripts/compare_geometry.py) on two exports with the same unique mesh-node names.

```sh
python3 -B scripts/compare_geometry.py baseline.glb new-finish.glb
```

Read the JSON and exit status. Zero means the compared geometry matches. One reports added, removed or changed mesh nodes. Two indicates an unsupported input or error. A renamed part appears removed and added. Confirm its identity independently.

This checks the default scene or sole scene of two static GLBs. It reads float32 positions and optional unsigned triangle indices in an embedded buffer. It supports ordinary named instances and parent transforms. Use a different path for compressed geometry, GPU instancing, skins, morphs or animations. Per file limits are 128 MiB, 4 MiB JSON, 10,000 nodes and 250,000 active triangles after expanding occurrences.

## Check

Start with exact comparison. If rounding is expected, `--grid-m` rounds each coordinate to a chosen grid in metres. Two nearby points can fall on opposite sides of a boundary, and a coarse grid can hide a change. Record the spacing and retain the exact result. Verify normals, material slots, UVs, pivots, cameras, lights and appearance separately. Matching world triangles cannot prove those stayed intact.

[glTF geometry and transforms](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) · [Metadata inspection](../../pipeline/inventory/guide.md)
