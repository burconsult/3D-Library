# Place an emitter where it can illuminate the room

Distinguish the visible fixture, the luminous surface and any analytic light. Decide which contributes energy to each pass. A glowing mesh and a matching area source can double the light if both feed indirect illumination. A decorative mesh alone may have no effect in a real-time renderer. Preserve known photometric data separately from artistic fill.

Find the physical mounting face. A room volume can extend above a suspended ceiling, and a strip can sit behind an opaque housing. Inspect the closest overhead intersections at several points. Construct the light in the fixture's local coordinates and transform its centre, axes and emission direction with the mount. Confirm the intended face is outward.

## Try it

Light a display shelf with a long rectangular emitter below a canopy. Cast short test rays from the centre and all four corners along the emitting normal, then towards the shelf. A lip that clears the centre can block one end. Check the aperture before increasing intensity. Rotate the shelf group and confirm that the light follows it.

## Check

Render direct illumination alone, then add the environment and indirect contribution separately. Lock camera and exposure. Inspect the ends of the shelf and the shadow above the fitting. Compare the actual light types in the delivery runtime against the source. A change to a point or spot approximation can alter highlights and falloff even if the mesh matches. Keep preview fill identified in the handoff.

[PBRT area emitters](https://pbr-book.org/4ed/Light_Sources/Area_Lights) · [Three.js RectAreaLight](https://threejs.org/docs/pages/RectAreaLight.html) · [glTF punctual lights](https://github.com/KhronosGroup/glTF/tree/main/extensions/2.0/Khronos/KHR_lights_punctual)
