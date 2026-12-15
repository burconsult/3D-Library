# React Three Fiber ownership

Keep the existing Canvas and check the installed React, Fiber, Drei and Three.js versions together. Keep scene hooks below Canvas. Put durable choices such as the selected product in React state. Use refs and the seconds delta from `useFrame` for continuous transforms. A callback with positive render priority takes over rendering, so assign it only when that callback chain draws the final frame.

For a viewer that often rests, use `frameloop="demand"`. Imperative mutations need `invalidate()`. It requests a future frame and coalesces repeated calls. Schedule the first frame on input and another while motion is still converging. Remove external change listeners on unmount.

Treat `useLoader` results for one URL as shared. Reusing geometry and textures saves memory. Mounting the same scene object in two places reparents it. Make an independent hierarchy per placement and clone only the materials whose values diverge. Fiber attempts to dispose declarative objects on unmount. A `primitive` needs a separate owner. Reserve `dispose={null}` for explicitly managed shared resources with a cleanup path.

## Try it

Display two chairs from the same URL. Animate only the selected chair using a ref and a target angle. Request another frame until the gap falls below a small tolerance, then snap to the target and stop.

## Check

The inactive chair keeps its colour and pose. Frame activity settles while idle and resumes on the next selection. Rapidly switch products, unmount and remount. Look for lost textures, duplicate controls and a stale last frame.

## Sources

[Fiber hooks](https://r3f.docs.pmnd.rs/api/hooks) · [Demand rendering and caching](https://r3f.docs.pmnd.rs/advanced/scaling-performance) · [Objects and disposal](https://r3f.docs.pmnd.rs/api/objects)
