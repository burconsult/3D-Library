# 3D Library

**One Codex skill with 67 practical guides** for building models, lighting scenes and getting them to run on the intended device. Start with a shot, a model or a rendering fault. The [skill](skills/3d-library/SKILL.md) selects a short guide, works in the existing stack and checks the result.

[Browse the catalog](skills/3d-library/catalog.md) · [Install locally](#install-locally) · [Trace the sources](skills/3d-library/sources.md) · [Reproduce the tests](evals/briefs.md)

## Where should the work happen?

| Path | When to use it | First test |
| --- | --- | --- |
| [Code only](skills/3d-library/references/production/procedural-models/guide.md) | Parameters, profiles or repeated parts describe the scene well. | Generate a small version, then film the closest turn and the busiest frame. |
| [Native tools](skills/3d-library/references/production/tool-choice/guide.md) | The deliverable needs an editable rig, a sculpt, measured geometry or a native render. | Check one difficult joint, section or crop in the receiving tool. |
| [Hybrid](skills/3d-library/references/production/hybrid-handoff/guide.md) | A particular piece needs detailed authoring or an offline calculation. | Round-trip one piece while keeping the existing runtime and camera. |

A 4K target determines output size. It leaves the modelling method open. The right test is whether the chosen path can deliver the closest view, required motion and next edit.

3D Library can deliver the shot on its own. For a longer edit, [Video Library](https://github.com/burconsult/Video-Library) can set the timing and assemble the cut. For an interactive page, [Design Library](https://github.com/burconsult/Design-Library) can lay out the controls. Test the closest pose with those controls visible before committing to the camera move.

## Tide · a shot built entirely in code

[![A wave of brass vanes in a gallery, rendered from procedural Three.js geometry.](docs/tide.png)](docs/tide.mp4)

[Watch the six-second film with stereo sound](docs/tide.mp4) · [Scene](examples/kinetic/scene.mjs) · [Motion](examples/kinetic/motion.mjs) · [Sound](examples/kinetic/sound.mjs) · [Reproduce it](evals/briefs.md#5-render-a-code-only-shot)

One extruded profile becomes 39 rotating brass vanes. The camera and vanes share a clock. Each vane triggers a synthesized tone as its upper opening swings forward. The browser draws the gallery with Three.js and TSL. All geometry and audio come from code. This small 1280 × 720 study demonstrates a technique from [Teddy’s procedural filmmaking notes](https://x.com/teddyaisi/status/2132481408660623437).

> Use `$3d-library` to build a pier out of profiles and repeated beams. Keep it code-only. At dusk a wave lifts the pontoon, the lamp swings and the reflection breaks. Show me the closest frame and the wake arriving before you render the whole shot.

## Courtyard · what does bounced light add?

| Cycles · zero bounces | Cycles · up to four bounces |
| --- | --- |
| ![A shaded vase and bowl stand in front of three sunlit arches.](docs/direct.png) | ![The same sun patch falls on the floor while bounced light warms the plaster and reveals the glaze.](docs/bounce.png) |

Follow the curved edge of the sunlight on the floor. It stays put. The wall above the bench takes on the colour of the paving. Both renders use the same camera, exposure, sky, sun and geometry. The comparison includes glossy reflections as well as diffuse bounce.

The [Design Library](https://github.com/burconsult/Design-Library) puts these frames in a [comparison slider](https://github.com/burconsult/Design-Library/blob/main/examples/README.md#courtyard). Move the divider across the vase to see where the reflected light reaches the grooves.

The idea came from [OpenAI’s Afterlight article](https://developers.openai.com/blog/building-afterlight-with-astra). The [courtyard](skills/3d-library/scripts/courtyard.py) is an original Blender scene you can rebuild and change. Its GLB exports the camera, sun, geometry and materials. The [browser comparison](evals/briefs.md) shows what still needs lighting in Three.js.

> Use `$3d-library` to build a walkable ceramics gallery from this plan. Keep the Three.js renderer. Let me try the route through the arches early. The shutters will open, so show me which light can be baked and what must change as they move.

## How strange can the scene get?

“Give the glaze a little character” keeps the experiment on the surface. “Go totally nuts with the light, but keep the model and camera” opens up the whole lighting design. The [art direction guide](skills/3d-library/references/production/art-direction/guide.md) starts from your brief and asks how far to go only when an open question would change the build.

Consider **Night Garden**. On the Design Library poster, visitors choose 20:00, 21:00 or 22:00. The bud stays closed while its shadow blooms. In 3D, try casting the shadow with a second flower hidden from the camera. Compare a centred bud with a golden-section split. Can the petals spread into empty space without touching the title? Check the silhouette in greyscale before choosing the colour of the light.

## Find a starting point

| If you’re working on… | Start here | What to check |
| --- | --- | --- |
| A 3D shot or simulation | [Shot brief](skills/3d-library/references/production/shot-brief/guide.md) · [Timing](skills/3d-library/references/production/timeline/guide.md) · [Offline capture](skills/3d-library/references/production/offline-capture/guide.md) | Contact, repeatable motion and output quality |
| A room, building or street | [Reference to blockout](skills/3d-library/references/scene/blockout/guide.md) · [Modular buildings](skills/3d-library/references/authoring/modular-building/guide.md) | Openings, human scale and the return view |
| A Blender model | [Hard surfaces](skills/3d-library/references/authoring/hard-surface/guide.md) · [Organic forms](skills/3d-library/references/authoring/organic-model/guide.md) · [Rigging](skills/3d-library/references/authoring/rig-animation/guide.md) | Silhouette, edge reflections and joint contact |
| An asset handoff | [GLB inspection](skills/3d-library/references/pipeline/inventory/guide.md) · [CAD and BIM](skills/3d-library/references/pipeline/cad-bim/guide.md) · [OpenUSD](skills/3d-library/references/pipeline/usd/guide.md) | Dimensions, pivots and named parts after export |
| Daylight and wet surfaces | [Hybrid GI](skills/3d-library/references/lighting/hybrid-gi/guide.md) · [Reflections](skills/3d-library/references/lighting/water/guide.md) | Fixed exposure, moving highlights and views through doors |
| A browser viewer | [Three.js](skills/3d-library/references/web/three-loop/guide.md) · [React Three Fiber](skills/3d-library/references/web/react-three-fiber/guide.md) · [WebGL 2](skills/3d-library/references/web/webgl-glsl/guide.md) | Loading, resizing, interaction and cleanup |
| A GPU pipeline | [TSL](skills/3d-library/references/web/three-tsl/guide.md) · [WebGPU](skills/3d-library/references/web/webgpu/guide.md) · [WGSL compute](skills/3d-library/references/web/wgsl-compute/guide.md) | Active backend, buffer layout and fallback |
| Native graphics | [C++](skills/3d-library/references/native/cpp-scene/guide.md) · [OpenGL](skills/3d-library/references/native/opengl-state/guide.md) · [Vulkan and Metal](skills/3d-library/references/native/gpu-sync/guide.md) | Transforms, state and safe resource reuse |
| A correction to an existing scene | [Marked views](skills/3d-library/references/checks/marked-views/guide.md) · [Surface boundaries](skills/3d-library/references/authoring/finish-boundaries/guide.md) · [Compare GLBs](skills/3d-library/references/checks/revision-geometry/guide.md) | The requested change and the surfaces that should stay the same |
| An intermittent defect | [Bad frame triage](skills/3d-library/references/checks/bad-frame/guide.md) · [Route replay](skills/3d-library/references/checks/replay/guide.md) | A repeatable before and after from the same pose |

## Install locally

Use Python 3.10+ and Git on macOS or Linux. In an existing full checkout, start with the two Python commands.

```sh
git clone https://github.com/burconsult/3D-Library.git &&
cd 3D-Library &&
python3 -B tools/check.py &&
python3 -B tools/install.py
```

The installer copies the committed skill to `~/.codex/skills/3d-library`. If you set `CODEX_HOME`, use an absolute path. The skill then goes in `$CODEX_HOME/skills/3d-library`. It leaves other skills alone. Start a fresh Codex session and use `$3d-library` explicitly or describe a 3D task.

The guides work offline. The two local GLB tools use only Python’s standard library. Optional exercises use Blender, a C++17 compiler or a local browser toolchain. Movie encoding uses FFmpeg.

> Use `$3d-library` to inspect this GLB before changing it. Explain why the metal looks black, preserve the hinge and named materials, and check the fix from a second angle.

To update, review the incoming changes and repeat the two commands from the updated checkout. The installer recognises previous committed copies and stops on unrecognised local changes. Move an edited copy outside the skills folder before replacing it. To uninstall, move the installed directory out of the skills folder. The source checkout remains available.

## Extend the library

[Source notes](skills/3d-library/sources.md) connect the article to its technical references and record seven GitHub comparisons. [Contribution notes](CONTRIBUTING.md) explain how to add a guide, check links and rerun tests. The catalog format, installer and installation tests draw on the local [Design Library](https://github.com/burconsult/Design-Library/tree/27266dfa18a20159f92ab77034edb25f67e145fb). Third-party skills and sample assets stay upstream.
