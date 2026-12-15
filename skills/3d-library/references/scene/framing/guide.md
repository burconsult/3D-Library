# Frame an object and keep the pivot useful

Evaluate the visible instance with its world transforms applied. Exclude helpers, lights, navigation geometry and accidental outliers from the bounds. For a moving object, use the union of representative poses when a steady frame matters. Keep the authored pivot for articulation. Move a presentation parent or change the camera target to frame it.

For a centred perspective camera with square pixels, let `v` be half the effective vertical field of view in radians and `a` the viewport width divided by height. The horizontal half-angle is `atan(a × tan(v))`. A bounding sphere of radius `r` centred on the optical axis fits at a distance of at least `r / sin(min(v, horizontalHalfAngle))`. Enlarge the radius for margin. Use the effective FOV after zoom. Keep near positive and closer than the nearest visible point. Place far beyond the farthest point, with room for movement. For off-centre views or asymmetric padding, project the corners and fit in screen space.

## Try it

At 60° vertical FOV a centred 1 m radius sphere needs 2 m on a landscape display. At 9∶16 it needs about 3.24 m before margins. Save a home pose containing target, camera orientation, distance and zoom. On resize preserve the current orbit direction and respect user zoom.

## Check

Test a portrait viewport, an open drawer and a reset while damping is active. Keep controls and camera in sync. Confirm the reset works twice and the model’s original hinge still opens about its authored axis.

[PerspectiveCamera](https://threejs.org/docs/pages/PerspectiveCamera.html) · [OrbitControls](https://threejs.org/docs/pages/OrbitControls.html)
