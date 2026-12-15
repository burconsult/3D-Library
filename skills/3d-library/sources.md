# Sources and local tools

## How the case study shaped the library

The starting point was Thomas Ricouard’s [Afterlight article](https://developers.openai.com/blog/building-afterlight-with-astra). The guides extract decisions a different project can test. The original courtyard, models, code and studies here were made independently.

| Question raised by the article | Follow the technical link | Apply it locally |
| --- | --- | --- |
| Which light can be computed once? | [Godot GI options](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/introduction_to_global_illumination.html) and [lightmaps](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/using_lightmap_gi.html) | [Hybrid lighting](references/lighting/hybrid-gi/guide.md) |
| How much light reaches a surface? | [PBRT path tracing](https://pbr-book.org/4ed/Light_Transport_I_Surface_Reflection/Path_Tracing) | [C++ numerical check](references/native/path-tracing/guide.md) |
| Why does a puddle need another view? | [Three.js render targets](https://threejs.org/manual/pages/rendertargets.html) and [Epic planar reflections](https://dev.epicgames.com/documentation/en-us/unreal-engine/planar-reflections-in-unreal-engine) | [Mirror visibility](references/lighting/water/guide.md) |
| How can a moving beam illuminate dust? | [PBRT scattering](https://www.pbr-book.org/4ed/Volume_Scattering/Volume_Scattering_Processes) | [Light and fog](references/lighting/moving-light/guide.md) |
| Is the display actually showing HDR? | [Chrome extended canvas output](https://developer.chrome.com/blog/new-in-webgpu-129) | [Colour pipeline](references/lighting/color/guide.md) |
| How can a doorway flash be reproduced? | [Playwright](https://playwright.dev/) and [3D depth limitations](https://docs.godotengine.org/en/stable/tutorials/3d/3d_rendering_limitations.html) | [Route replay](references/checks/replay/guide.md) |

The article also points to [Void Explorer](https://developers.openai.com/blog/how-to-build-games-with-astra), [WebGL](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API), [GLSL](https://developer.mozilla.org/en-US/docs/Games/Techniques/3D_on_the_web/GLSL_Shaders), [Vite](https://vite.dev/guide/), [sharp](https://sharp.pixelplumbing.com/) and [Web Audio](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API). These are examples of tools selected for one project. The sample counts, bake cost and architecture of that demo are specific to its goals. Its WebGL rendering and WebGPU display path are distinct from the library’s own two-renderer test.

## Procedural filmmaking

[Teddy’s post on code-driven scenes](https://x.com/teddyaisi/status/2132481408660623437) informed the [production choices](references/production/tool-choice/guide.md), [deterministic timing](references/production/timeline/guide.md), [motion-based audio](references/production/motion-audio/guide.md) and [iteration workflow](references/production/iteration/guide.md). The examples here are independent. Choose tools from the requested output and a trial shot. Measure throughput locally before estimating a deadline.

## Existing skills and GitHub

The local Design Library supplied the single-entry catalog pattern. The [review records](reviewed-sources.json) identify individual comparison files by Git blob ID. Links below follow upstream branches and may change. This review covered topic choice and workflows. It did not audit entire repositories.

- [CloudAI-X/threejs-skills](https://github.com/CloudAI-X/threejs-skills/blob/main/skills/threejs-lighting/SKILL.md) covers light types, environment lighting and probes.
- [czlonkowski/blender-web-3d-skill](https://github.com/czlonkowski/blender-web-3d-skill/blob/main/plugins/blender-web-3d/skills/blender-web-3d/SKILL.md) covers scripted modelling, viewer and export handoff.
- [cesartevisual/threejs-skills](https://github.com/cesartevisual/threejs-skills/blob/main/skills/threejs-webgpu/SKILL.md) covers backend migration and shader portability.
- [emiliodominguez/threejs-skills](https://github.com/emiliodominguez/threejs-skills/blob/main/skills/threejs-model-inspect/SKILL.md) covers model inspection before writing viewer code.
- [scenario-labs/skills](https://github.com/scenario-labs/skills/blob/main/skills/dcc/blender/scenario-blender-expert/SKILL.md) covers Blender modelling and preflight.
- [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills/blob/main/README.md) covers Blender workflow coverage and headless tooling.
- [wolffe/three.js-skills](https://github.com/wolffe/three.js-skills/blob/master/README.md) covers specialist scene, water and procedural modelling coverage.

These references informed coverage. Use the primary sources in each guide for implementation details and verify the project’s version. No third-party skill instructions, downloaded models, plugins, MCP bridges, remote services or installers are bundled. Check the terms of specific assets before reuse.

## What can run locally

- The Python [inventory](scripts/inspect_gltf.py) reads one local file and prints JSON. It ignores binary payloads and URI targets. The output may contain private object names.
- The [geometry comparison](scripts/compare_geometry.py) reads the embedded mesh data of two static GLBs locally. It reports mesh-node names and triangle changes. See [scope and limits](references/checks/revision-geometry/guide.md) before using it on large or animated files.
- The Blender [courtyard generator](scripts/courtyard.py) creates a fresh scene in a dedicated background process. It writes two PNGs, a blend file and a GLB into a new output directory, using CPU rendering. Use the [documented invocation](references/lighting/hybrid-gi/guide.md). Keep it separate from interactive work.
- The C++17 [transport reference](references/native/path-tracing/transport.cpp) computes known integrals and returns a failing status if they drift. Build it in a temporary directory.

None of these helpers installs packages, uploads data or starts a service. Their [SHA-256 digests](sources.lock.json) detect drift from the checked-in versions. Review code changes alongside hash changes. A matching digest alone cannot establish trust.
