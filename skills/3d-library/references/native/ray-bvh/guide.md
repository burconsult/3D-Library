# Rays, visibility and BVHs

Start with a brute-force triangle query as a reference. Separate closest-hit queries for picking and shading from any-hit queries for opaque shadows. For cutout geometry, reject transparent texels before accepting a blocker. Bound a finite light segment so geometry beyond the emitter cannot cast a shadow.

For repeated models, build a bounding volume hierarchy over each mesh and another over instance bounds. Transform each world ray into local space with the inverse instance transform. Leaving the local direction unnormalized preserves the ray parameter under affine transforms. If the intersection routine requires unit directions, rescale the interval and convert hit distances back before comparing instances.

Clip each ray interval against the box slabs. Handle a parallel ray by testing whether its origin falls inside that slab. Visit the nearer child first and tighten the upper bound after a closer hit. Refit bounds for small edits. Rebuild when overlapping bounds push traversal cost up. For secondary rays, offset the origin using position error bounds and the geometric normal oriented toward the outgoing side.

## Try it

Trace a centre ray through two differently scaled copies of the same arch. Place a point light between them. Move one copy past the light and refit its ancestors.

## Check

Compare hit distances against brute force within a scale-aware tolerance. Include rays on slab boundaries, parallel rays, origins inside boxes and rays along shared triangle edges. Allow either adjacent face for exact ties. A farther arch should stop shadowing once it passes the light. Track node visits and triangle tests separately from build time.

## Sources

[PBRT BVH traversal](https://pbr-book.org/4ed/Primitives_and_Intersection_Acceleration/Bounding_Volume_Hierarchies) · [Ray origin errors](https://pbr-book.org/4ed/Shapes/Managing_Rounding_Error) · [Embree CPU ray tracing kernels](https://github.com/RenderKit/embree)
