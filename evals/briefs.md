# Reproduce the checks

Run the commands from the repository root. Use a new temporary directory for generated work. Blender rendered the two Courtyard stills in section 1 on 15 December 2026. The browser checks in sections 2 and 5 produced the Three.js views of Courtyard and Tide.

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

## 5. Render a code-only shot

[Tide](../docs/tide.mp4) uses a generated profile, procedural materials and a shared clock. It imports no models, images or audio recordings. The renderer and browser checks use the local packages from section 2. For the film, use Node, FFmpeg with libx264 and AAC, and ffprobe. A four-frame check runs without FFmpeg or Blender.

To reproduce the [README still](../docs/tide.png), run the first browser check below with WebGPU and open `$work/stills/frame-0036.png`. Frame 36 falls 1.5 seconds into the shot at 24 fps.

```sh
work=$(mktemp -d)
node tools/check-kinetic.cjs "$work/stills"
node tools/check-kinetic.cjs "$work/fallback" --webgl
node tools/check-kinetic.cjs "$work/frames" --sequence
node examples/kinetic/sound.mjs "$work/mix.wav"
ffmpeg -n -framerate 24 -start_number 0 -i "$work/frames/frame-%04d.png" -i "$work/mix.wav" \
  -map 0:v:0 -map 1:a:0 -c:v libx264 -crf 16 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -movflags +faststart "$work/tide.mp4"
ffprobe -v error -show_entries stream=codec_name,width,height,avg_frame_rate,nb_frames,duration,channels "$work/tide.mp4"
```

The [harness](../tools/check-kinetic.cjs) records the active backend, checks for frozen frames and returns to frames 0 and 36 after rendering later times. It compares transforms and captured PNGs within the same run. The image comparison is intentionally strict for this controlled scene. Different devices can produce different pixels. The [motion module](../examples/kinetic/motion.mjs) defines the pose independently of render speed. The [sound generator](../examples/kinetic/sound.mjs) maps each vane's forward crossing to a tone, places it relative to the camera and wraps its decay through the loop boundary. This is a creative sonification.

The [recorded WebGPU run](../docs/browser/tide.json) produced 144 frames at 24 fps for a six-second, 1280 × 720 preview with 48 kHz stereo. The renderer used twice the output dimensions in each axis for spatial supersampling and a single instant per frame. A [separate four-frame check](../docs/browser/tide-webgl.json) exercised WebGL 2. On each backend both repeated captures matched within the run. The [offline capture guide](../skills/3d-library/references/production/offline-capture/guide.md) describes additional temporal and aperture sampling for shots that need them.

## 6. Verify a finish-only revision

```sh
python3 -B skills/3d-library/scripts/compare_geometry.py before.glb after.glb
python3 -B -m unittest discover -s tests -p test_geometry.py -v
```

Supply two static GLB files for the first command. The second runs on disposable fixtures. In a separate courtyard trial the [geometry checker](../skills/3d-library/references/checks/revision-geometry/guide.md) accepted a base-colour change. Substituting a duplicate face for a different triangle on the arcade preserved the 19 mesh nodes and 96,776 triangles. The checker still reported one removed and one added triangle on the affected node. The comparison checks world-space positions and winding. A separate visual test is needed for surface normals and materials.

## 7. Exercise tool selection

A separate reader used the [tool decision guide](../skills/3d-library/references/production/tool-choice/guide.md) to plan three unfamiliar requests. These were planning exercises.

| Brief | Decision | First check |
| --- | --- | --- |
| A wave of 10,000 glass flags in a browser, no imported assets or Blender | Procedural geometry and a shared clock, starting with WebGL 2 on the uncertain device | Test the closest hinges, overlaps and frame cost at delivery resolution. |
| A folding creature for an animator who needs an editable blend file | Native sculpt and rig | Test the joint at rest, halfway and fully open before adding surface detail. |
| An existing Three.js theatre with one inadequate carved detail | Trial one sculpted GLB and retain the runtime camera and lighting cues | Compare both versions on the exact close move and grazing light cue. |

## 8. Give the lighting designer a free hand

On 17 December 2026, two independent readers tried the same brief using successive drafts of [Art direction](../skills/3d-library/references/production/art-direction/guide.md). These were written proposals. No CAD file or render was involved.

> Go absolutely bonkers with the lighting. Keep the kettle, finish, white backdrop, fixed camera and 4:5 crop. Leave the top left clear for the title.

The first pitch echoed the draft’s shadow example. The kettle stood upright while its shadow poured. We moved the example out of the guide and asked readers to start with the object’s own details. The second pitch made the panes of a reflected kitchen window break into bubbles as they rose towards the lid. It proposed testing the reflection against a plain window at the same exposure, then checking recognition at phone size. This pair shows two possible treatments. It cannot tell us how often the guide influences a pitch.

In a separate repair brief, the shadows “go absolutely wild” as an exhibition model rotates. The reader suggested replaying the failing angle with the camera fixed and checking whether the light or its target turned with the model. The requested outcome stayed the original look.
