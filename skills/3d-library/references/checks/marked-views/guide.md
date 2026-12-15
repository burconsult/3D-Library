# Resolve a marked image to an editable part

Recover the exact render or screenshot, scene revision, camera, crop, section planes and visible layers. Track the transform from the original image to the annotated copy. Subtract the displayed image origin and letterbox margins before normalizing. Undo zoom and crop. Reject points outside the image. If the model has changed, replay the annotation on the recorded revision and confirm that the same part still exists.

Use the shape to decide where to sample. Start at an arrowhead, follow an open stroke or sample the true interior of a closed shape. The centre of a concave mark can lie outside it. Collect visible surface hits in the camera’s clip range. Match the renderer’s hidden layers, clipping planes and occlusion. An ordinary ray test may hit a transparent pane or an alpha-cutout face first. Use an ID pass or another view for ambiguous depth.

## Try it

A 1600 × 900 image fits inside an 800 × 600 review panel. The picture occupies rows 75 through 524. A pin at panel position (600, 150) corresponds to image position (1200, 150) in continuous edge coordinates. Cast the ray from the original camera. Confirm the selected plaque independently from its frame and screws.

## Check

Overlay the proposed region on the original image. Check a mark on the boundary and one through glass. Resolve separate marks independently. If several objects remain plausible, show the alternatives before making a broad edit. Compare affected faces and protected surroundings after the change.

[Web Annotation targets and selectors](https://www.w3.org/TR/annotation-model/) · [Three.js ray intersections](https://threejs.org/docs/pages/Raycaster.html) · [Surface boundaries](../../authoring/finish-boundaries/guide.md)
