# Choosing and checking a Blender render

Test the hardest part of the shot early. A camera pan past glass, a thin shadow or a dim reflected face can determine whether an interactive EEVEE render is sufficient or a Cycles path trace earns its cost. When the delivery engine is fixed, use a second engine only as a diagnostic.

Lock the frame, camera, scene lights, world, exposure and view transform. Match output dimensions and render percentage. Compare a small crop at final pixel density before reducing quality for the full sequence.

- For EEVEE, test what happens as a reflected source leaves the screen. Screen-space tracing has limited depth and visibility information. Investigate a suitable light probe or another supported reflection path when that limitation affects the shot.
- For Cycles, compare a raw crop with its denoised counterpart. If noise survives, inspect adaptive sampling and the maximum sample count together. Lowering the noise threshold can help only while the renderer still has budget to take more samples. If fine lines disappear after denoising, compare a better sampled reference.

## Try it

Frame a glass cabinet reflecting a bright shop sign. Pan until the sign leaves the camera view while its reflection should still be visible. Save the frames just before and after the exit.

## Check

Watch the pair at delivery size. A reflection that disappears at the frame edge suggests a visibility limitation. Grain that changes between otherwise identical renders suggests sampling. Inspect several consecutive frames for shimmering and record seconds per frame before committing to a long sequence.

[EEVEE limitations](https://docs.blender.org/manual/en/latest/render/eevee/limitations/limitations.html) · [Cycles sampling and denoising](https://docs.blender.org/manual/en/5.3/render/cycles/render_settings/sampling.html)
