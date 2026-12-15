# Decide what to bake and what to update

List what changes during the shot or walk. A fixed interior with a moving observer can reuse diffuse illumination. Reflections change with the eye. An opening door changes visibility and may also change indirect light. A moving sun rules out a single fixed daylight solution unless the mismatch is acceptable. Use discrete lighting states, a dynamic method or a constrained time of day based on the brief.

Assign one owner per light contribution. For example, draw direct sun with a shadow map, store skylight and indirect irradiance separately, and sample diffuse probes for moving props. Record UV set, atlas mapping, exposure scale and whether the map already contains albedo or the Lambertian factor. Avoid adding the same environment twice. Keep probes inside the occupied volume, denser around transitions, and reject interpolation through partitions. Rebuild affected lighting when geometry, albedo or static lights change.

## Try it

From the skill directory, generate an original ceramics courtyard in a new directory using [courtyard.py](../../../scripts/courtyard.py). Use a disposable background process. This example ran in Blender 5.2.1.

```sh
out=$(mktemp -d) && blender --background --factory-startup --disable-autoexec \
  --python-exit-code 1 --python scripts/courtyard.py -- "$out/study" --samples 32
```

The script creates two PNGs, an editable Blender scene and a GLB with camera, materials and sun. Cycles changes the total bounce limit from zero to four. The difference includes glossy transport. The GLB carries geometry and lighting inputs without Cycles’ indirect solution.

## Check

The sun patch stays anchored while shaded plaster warms. For a diffuse-only comparison isolate the indirect diffuse pass, hold exposure and camera fixed, and use linear values before denoising. Walk a prop through the transition and check for sudden changes or stale shadows.

[Afterlight](https://developers.openai.com/blog/building-afterlight-with-astra) · [Lightmaps](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/using_lightmap_gi.html) · [Light probes](https://docs.unity3d.com/6000.0/Documentation/Manual/LightProbes.html) · [C++ bake](../../native/lightmap-baker/guide.md)
