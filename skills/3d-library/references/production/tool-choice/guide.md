# Choose the shortest path that can prove the shot

Start with the requested artifact, viewing distance, interactivity, allowed inputs and next edit. A high-resolution image, a large object count or ambitious realism alone gives no reason to add an authoring package. A requested editable Blender file is a real delivery constraint. Respect an existing working stack.

| Situation | First path | Evidence that would change the choice |
| --- | --- | --- |
| A parameterized structure, repeating assembly, school of animals or moving water in a browser | Generate shapes and motion in code. Use the project's current renderer. | A close-up shows specific forms the generator cannot yet express. Test a better profile or one authored part. |
| An editable sculpt, character rig, precise UV layout or art-directed still | Work in the native authoring tool that supports the next edit. Automate repeatable parts if useful. | The only remaining deliverable is a fixed view. Finish there unless a runtime is required. |
| Browser experience with a few complex static pieces or reused light transport | Keep the live scene in code. Build or bake only those pieces offline. | If the export loses the key detail or invalidates on every edit, revisit the split. |
| A measured model or existing asset | Inspect the original and use a compatible reader. | Add conversion or repair only where the receiving application needs it. |
| A custom numerical kernel | Test the smallest calculation on CPU or the existing GPU path. | Move work to C++, WebAssembly or compute when measured cost or a required capability justifies the boundary. |

Separate these choices when the brief is open.

- **Geometry source.** A browser delivery target can use offline assets. A requirement to generate everything inside the browser excludes a Blender generator, even one written in Python. If imports are prohibited, keep geometry generated locally and respect any additional restrictions on libraries or build tools.
- **Renderer.** Keep a working WebGL 2 path for a scene that needs ordinary draws. Try WebGPU and TSL when a required compute stage, shader graph or measured bottleneck warrants it. Confirm the active backend and test any promised fallback.
- **Capture.** Live interaction needs a frame budget. An offline film can step the same scene independently of playback speed. A capture harness or encoder does not change how the models were built.

## Try it

For a concert hall, code the seating, rails, lighting cues and camera. Test a close aisle turn and the back row. If a hand-carved crest fills the frame and the brief permits it, author that mesh separately. For a browser-generated, no-import brief, generate its relief from curves and sections in code.

## Check

Compare the same hardest view, motion, edit time and delivery format. A generator written in Blender Python still requires Blender. A headless browser or video encoder is an output tool. Distinguish those dependencies from imported models and preserve the user’s constraints.

[Three.js procedural geometry](https://threejs.org/docs/pages/BufferGeometry.html) · [glTF asset pipeline](https://www.khronos.org/blog/art-pipeline-for-gltf) · [Afterlight’s custom lighting split](https://developers.openai.com/blog/building-afterlight-with-astra)
