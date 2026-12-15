# Blender to glTF and GLB

Identify what the receiving application needs to address by name. Preserve those nodes, pivots, material slots and animation clips. Export a dedicated collection or explicit selection, including necessary parents and armatures. Exclude construction meshes and preview lights unless needed.

- glTF uses metres in a right-handed system with +Y up. Let the exporter perform the axis conversion once. Compare a known length and an asymmetric landmark after loading.
- Use supported Principled BSDF connections. Bake procedural inputs the exporter cannot translate. Treat base colour and emissive images as colour. Treat normal and packed material maps as data. For a packed ORM image, green carries roughness and blue carries metallic. Verify that occlusion references the red channel in the exported material.
- Test the simplest version before compression. Check that required extensions are supported by the recipient. For a single-file delivery, inspect references even when the extension is `.glb`.

## Try it

Export a 0.6 m wide cabinet with a hinged door. Keep the door pivot on the hinge line. Run the local [metadata inspector](../../../scripts/inspect_gltf.py) from the skill directory.

```sh
python3 -B scripts/inspect_gltf.py cabinet.glb
```

Review the JSON alongside the intended contents. The inspector does not load dependencies or prove conformance.

## Check

Run the [Khronos validator](https://github.com/KhronosGroup/glTF-Validator) locally when available. Load the result in a clean destination scene. Check the width, rotate the door halfway, inspect both sides and play every requested clip. For a self-contained asset, repeat with only the GLB available.

[Blender glTF exporter](https://docs.blender.org/manual/en/5.2/addons/scene_gltf2.html) · [glTF specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) · [Khronos implementation](https://github.com/KhronosGroup/glTF-Blender-IO)
