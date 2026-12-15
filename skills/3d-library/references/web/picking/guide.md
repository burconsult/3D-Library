# Pick and drag 3D parts

For an axis-aligned, borderless canvas, normalize the pointer’s client coordinates against its current CSS rectangle. For split screens use the active viewport’s rectangle in the same coordinate system. A pixel ratio multiplier here makes the hit drift.

```text
x = 2 * (clientX - left) / width - 1
y = 1 - 2 * (clientY - top) / height
```

Update camera and object world matrices after changes. Pass the normalized point and that viewport’s camera to `Raycaster.setFromCamera`. Include opaque blockers in the hit list, ignore decoration via layers and map the closest relevant hit to an application ID. For instances, combine the mesh identity and `instanceId`. A GPU-only displacement may require a CPU proxy or a matching ID pass.

Capture the active pointer on press. Drag on a world plane through the grab point that contains the movement axis. If the ray runs nearly parallel to the plane, switch to a projected screen control or hold the last valid point. Retain the initial offset to prevent snapping, convert the target back to parent-local space and constrain the intended axes. Suspend competing controls. Restore them on release, cancellation or lost capture. In Fiber, stop propagation on an opaque interactive surface to block hits behind it.

## Try it

Mount a drawer in a rotated cabinet. Project drag travel onto the drawer’s local slide direction and clamp to its mechanical range. Offer the same open and close action through a keyboard-operable control.

## Check

Pick the handle after scrolling and resizing at two pixel ratios. Drag outside the canvas and release. The drawer remains on its rail, the camera responds again and the back panel cannot be selected through the closed front.

## Sources

[Three.js Raycaster](https://threejs.org/docs/pages/Raycaster.html) · [Element bounds](https://developer.mozilla.org/en-US/docs/Web/API/Element/getBoundingClientRect) · [Pointer capture](https://developer.mozilla.org/en-US/docs/Web/API/Element/setPointerCapture) · [Fiber pointer propagation](https://r3f.docs.pmnd.rs/api/events)
