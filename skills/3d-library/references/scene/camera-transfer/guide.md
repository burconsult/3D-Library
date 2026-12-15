# Carry one camera between Blender and the browser

A camera name or a focal length alone cannot reproduce a view. Save the evaluated world pose, projection type, field of view or orthographic extents, principal point or lens shift, near and far limits, output size, pixel aspect and crop. Record section planes and hidden objects separately from the camera. Include the scene revision and animation time.

- Transform the eye and target as points. Transform forward and up as directions. Convert axes and units once, retain roll and rebuild an orthonormal basis. Remember that animated constraints can change the evaluated pose.
- For a centred perspective view with square pixels, `tan(verticalFOV/2) = tan(horizontalFOV/2) / aspect`. Three.js perspective FOV uses vertical degrees. glTF stores `yfov` in radians. Consider Blender sensor fit and render dimensions before converting lens length. A shifted view may need an off-axis projection or separate metadata.
- Keep the reference frame's aspect when comparing. Use letterboxing to prevent an accidental crop. Save a distinct exploration start if the reference camera is outside an intentionally cut wall.

## Try it

Render a portrait doorway with a rolled camera and one asymmetric handle. Record pixel positions at the near jamb, handle, far horizon and both frame corners. Recreate the camera in the viewer before enabling orbit controls or post effects.

## Check

A uniform offset suggests shift or cropping. A growing radial discrepancy suggests lens or aspect mismatch. Near and far landmarks moving differently suggests a pose or scale error. Compare neutral silhouettes first. Restore the production visibility set and verify the camera again after reopening.

[Blender camera settings](https://docs.blender.org/manual/en/latest/render/cameras.html) · [Three.js perspective camera](https://threejs.org/docs/pages/PerspectiveCamera.html) · [glTF cameras](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html#cameras)
