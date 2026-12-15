# Verify what actually changed in the delivered view

Choose a reference frame, list the intended changes and identify what should survive. Compare like with like. Use the evaluated native geometry including render modifiers as the baseline when a lightweight preview omits bevels or instances. Match the camera, crop, visibility and lighting. An optional photographic treatment is another output to review alongside the original render.

Keep a full-frame pair for composition and unscaled crops with their original pixel offsets for small defects. Use a material or object ID pass for shape changes. Colour missing pixels one way and extra pixels another. Measure nearest boundary distances in both directions, then inspect the worst region as well as a percentile. An empty contour means there is nothing to measure on that side. Report a vanished object directly.

## Try it

A new finish makes an embossed sign appear flat. Compare the silhouette, normals, unlit base colour and grazing-light crop. If the embossing remains in the depth pass, investigate shading before remodelling. If the change appears only in a retouched still, keep the original model intact and correct the presentation step.

## Check

Reopen the actual deliverable at its intended size. Verify the saved dimensions and inspect dark or clipped areas. Look at a second viewpoint for hidden geometry changes. Revisit every marked defect from its original pose. A successful file check, a visual improvement and a reviewer’s approval answer different questions. State which were observed and what remains unresolved.

[Blender render passes](https://docs.blender.org/manual/en/latest/render/layers/passes.html) · [OpenCV distance transforms](https://docs.opencv.org/4.x/d7/d1b/group__imgproc__misc.html) · [Camera handoff](../../scene/camera-transfer/guide.md)
