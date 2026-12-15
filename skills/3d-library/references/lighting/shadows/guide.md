# Stabilize sun and contact shadows

Inspect the shadow camera separately from the main view. Draw its frustum, the depth texture and the receiver’s projected coordinates. Fit the light-space bounds to the visible receivers plus significant upstream occluders, including pieces just outside the main camera. Tighten the light’s depth range. A 2048-wide orthographic shadow map spanning 40 m resolves roughly 19.5 mm per texel horizontally before filtering and projection onto a sloped surface.

Tune bias against a sloped plane and a touching object. Depth bias can suppress self-shadow acne but detach a foot. Normal offsets can thin a wall or shift a silhouette. Verify sign and units for the actual API and depth convention. When a directional light follows the viewer, stabilize the extent and snap its centre to the light-space texel grid. Consider overlapping, blended cascades for long views.

## Try it

In a sunlit arcade, cache unmoving casters and update a display stand’s shadow on movement. Combine compatible visibility terms before lighting so overlap stays equally dark. When toggling shadows in a running renderer, verify the material shader variants also refresh. In the Three.js r187 courtyard test, marking affected materials with `needsUpdate = true` after the toggle refreshed the WebGL shading. Invalidate the cached map when a shutter, cut-out texture or sun direction changes. For an engine with one combined map, rendering all relevant casters may be simpler.

## Check

Slide a camera by less than one shadow texel, then cross a cascade split. Watch the shadow of a thin railing, a foot touching the floor and the area behind an opening door. Measure extra shadow draws independently. If thin geometry vanishes, inspect culling and alpha tests in the shadow pass.

[Microsoft shadow depth techniques](https://learn.microsoft.com/en-us/windows/win32/dxtecharts/common-techniques-to-improve-shadow-depth-maps) · [Three.js shadows](https://threejs.org/manual/pages/shadows.html)
