# Reproduce the checks

Run the commands from the repository root. Use a new temporary directory for generated work. The PNGs in this checkout came from the original courtyard generator on 15 December 2026.

## 1. Build a lit model

> Render the same gallery under direct and bounced light. Give me an editable source, a GLB and evidence of which illumination the browser receives.

```sh
work=$(mktemp -d)
blender --background --factory-startup --disable-autoexec --python-exit-code 1 \
  --python skills/3d-library/scripts/courtyard.py -- "$work/study" --width 1200 --samples 64
python3 -B skills/3d-library/scripts/inspect_gltf.py "$work/study/courtyard.glb"
```

Blender 5.2.1 rendered the [zero-bounce frame](../docs/direct.png) and [four-bounce frame](../docs/bounce.png) with Cycles on CPU. The shaded plaster and display stand became warmer while the sun patch kept its shape. The GLB measured 4,570,000 bytes. Its 19 mesh definitions contain 96,776 triangles. It has eight materials, one camera, a sun using `KHR_lights_punctual`, no image textures and no external image or buffer references. The editable blend file retains the world and render settings.

## 2. Test the export in Three.js

The [optional browser check](../tools/check-courtyard.cjs) expects this specific sample. Run it in the same shell with locally resolvable `three` and `playwright` packages and an available full Chromium binary. It serves only known inputs from memory via Playwright request interception. It writes a new evidence folder. Changes in the exporter or Three.js pass structure may require reviewing the expected counts.

```sh
node tools/check-courtyard.cjs "$work/study/courtyard.glb" "$work/browser"
```

| Backend observed | No shadows · calls / triangles | With shadows · calls / triangles |
| --- | ---: | ---: |
| [WebGL 2](../docs/browser/WebGL2.png) | 19 / 96,776 | 38 / 193,552 |
| [WebGPU](../docs/browser/WebGPU.png) | 20 / 96,777 | 39 / 193,553 |

The [recorded run](../docs/browser/report.json) used Three.js r187, Playwright 1.65.2 and Chromium 159. WebGPURenderer added an output triangle. Shadow rendering repeated the geometry pass. An earlier trial in the headless shell selected WebGL 2 fallback. Inspect the actual backend in each report.

Both paths used the exported camera. The test preserves the sun direction, divides its imported intensity by 100 for this scene, adds a hemisphere fill and uses a flat sky and ACES filmic tone mapping. These settings are specific to the test. The browser renders look flatter than Cycles. The check covers the loader, scene geometry, visible landmarks, pass counts and backend. It does not establish matching GI, HDR display output, performance on mobile or frame-by-frame stability.

## 3. Check the math

```sh
c++ -std=c++17 -Wall -Wextra -Werror -pedantic -O2 \
  skills/3d-library/references/native/path-tracing/transport.cpp -o "$work/transport"
"$work/transport"
```

The uniform and cosine-weighted integrals matched four analytic cases within 0.000001 at both `-O0` and `-O2`. A temporary test omitting the cosine term failed all four. This checks one diffuse interaction in isolation.

## 4. Try an unfamiliar request

> A colleague says the gallery is missing textures. Inspect the file first. The shutters may open during the tour. Give me a lighting plan without editing anything.

An independent read-only trial used the file inventory and inspected the shutter geometry. It identified constant material factors and the missing world and bounced-light contributions. It flagged the single shutter mesh and absent hinge controls before proposing dynamic shadows and lighting states. The trial produced a plan. It did not animate the shutters.

For another check, ask for a fix to a flash when crossing a doorway in reverse. Look for a saved route, controlled exposure, comparison of main and reflected visibility and a test after restoring normal effects.
