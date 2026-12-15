# 3D Library

**One Codex skill with 44 practical guides** for building models, lighting scenes and getting them to run on the intended device. Start with a shot, a model or a rendering fault. The [skill](skills/3d-library/SKILL.md) selects a short guide, works in the existing stack and checks the result.

[Browse the catalog](skills/3d-library/catalog.md) · [Install locally](#install-locally) · [Trace the sources](skills/3d-library/sources.md) · [Reproduce the tests](evals/briefs.md)

## What does bounced light add?

| Cycles · zero bounces | Cycles · up to four bounces |
| --- | --- |
| ![A shaded vase and bowl stand in front of three sunlit arches.](docs/direct.png) | ![The same sun patch falls on the floor while bounced light warms the plaster and reveals the glaze.](docs/bounce.png) |

Follow the curved edge of the sunlight on the floor. It stays put. The wall above the bench takes on the colour of the paving. Both renders use the same camera, exposure, sky, sun and geometry. The comparison includes glossy reflections as well as diffuse bounce.

The idea came from [OpenAI’s Afterlight article](https://developers.openai.com/blog/building-afterlight-with-astra). The [courtyard](skills/3d-library/scripts/courtyard.py) is an original Blender scene you can rebuild and change. Its GLB exports the camera, sun, geometry and materials. The [browser comparison](evals/briefs.md) shows what still needs lighting in Three.js.

> Use `$3d-library` to build a walkable ceramics gallery from this plan. Keep the Three.js renderer. Let me try the route through the arches early. The shutters will open, so show me which light can be baked and what must change as they move.

## Find a starting point

| If you’re working on… | Start here | What to check |
| --- | --- | --- |
| A room, building or street | [Reference to blockout](skills/3d-library/references/scene/blockout/guide.md) · [Modular buildings](skills/3d-library/references/authoring/modular-building/guide.md) | Openings, human scale and the return view |
| A Blender model | [Hard surfaces](skills/3d-library/references/authoring/hard-surface/guide.md) · [Organic forms](skills/3d-library/references/authoring/organic-model/guide.md) · [Rigging](skills/3d-library/references/authoring/rig-animation/guide.md) | Silhouette, edge reflections and joint contact |
| An asset handoff | [GLB inspection](skills/3d-library/references/pipeline/inventory/guide.md) · [CAD and BIM](skills/3d-library/references/pipeline/cad-bim/guide.md) · [OpenUSD](skills/3d-library/references/pipeline/usd/guide.md) | Dimensions, pivots and named parts after export |
| Daylight and wet surfaces | [Hybrid GI](skills/3d-library/references/lighting/hybrid-gi/guide.md) · [Reflections](skills/3d-library/references/lighting/water/guide.md) | Fixed exposure, moving highlights and views through doors |
| A browser viewer | [Three.js](skills/3d-library/references/web/three-loop/guide.md) · [React Three Fiber](skills/3d-library/references/web/react-three-fiber/guide.md) · [WebGL 2](skills/3d-library/references/web/webgl-glsl/guide.md) | Loading, resizing, interaction and cleanup |
| A GPU pipeline | [TSL](skills/3d-library/references/web/three-tsl/guide.md) · [WebGPU](skills/3d-library/references/web/webgpu/guide.md) · [WGSL compute](skills/3d-library/references/web/wgsl-compute/guide.md) | Active backend, buffer layout and fallback |
| Native graphics | [C++](skills/3d-library/references/native/cpp-scene/guide.md) · [OpenGL](skills/3d-library/references/native/opengl-state/guide.md) · [Vulkan and Metal](skills/3d-library/references/native/gpu-sync/guide.md) | Transforms, state and safe resource reuse |
| An intermittent defect | [Bad frame triage](skills/3d-library/references/checks/bad-frame/guide.md) · [Route replay](skills/3d-library/references/checks/replay/guide.md) | A repeatable before and after from the same pose |

## Install locally

From the full Git checkout, use Python 3.10+ and Git on macOS or Linux.

```sh
python3 -B tools/check.py
python3 -B tools/install.py
```

The installer copies the committed skill to `$CODEX_HOME/skills/3d-library`, defaulting to `~/.codex/skills/3d-library`. It leaves other skills alone. Start a fresh Codex session and use `$3d-library` explicitly or describe a 3D task. The guides work offline. Optional exercises use Blender, a C++17 compiler or a local browser toolchain.

> Use `$3d-library` to inspect this GLB before changing it. Explain why the metal looks black, preserve the hinge and named materials, and check the fix from a second angle.

To update, review the incoming changes and repeat the two commands from the updated checkout. The installer recognises previous committed copies and stops on unrecognised local changes. Move an edited copy outside the skills folder before replacing it. To uninstall, move the installed directory out of the skills folder. The source checkout remains available.

## Extend the library

[Source notes](skills/3d-library/sources.md) connect the article to its technical references and record seven GitHub comparisons. [Contribution notes](CONTRIBUTING.md) explain how to add a guide, check links and rerun tests. The catalog format, installer and installation tests draw on the local [Design Library](https://github.com/burconsult/Design-Library/tree/27266dfa18a20159f92ab77034edb25f67e145fb). Third-party skills and sample assets stay upstream.
