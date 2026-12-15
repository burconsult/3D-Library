# Keep physical patterns aligned across parts

Choose the dimensions of the visible piece, the joint and the repeat independently. For a 98 mm face with a 2 mm joint the repeat is 100 mm. A swatch containing its own border can create a second joint when fed into a procedural grid. Inspect one unshaded repeat before building the full material.

Define an origin and two orthonormal tangent directions on the installed surface. For world point `P`, use `dot(P − origin, tangent) / pitch` for each repeat coordinate with all lengths in the same unit. A vertical wall needs a vertical course axis. Reusing a floor projection there can collapse rows to stripes. For a moving assembly, evaluate in a shared assembly frame so the material travels with the parts.

Keep a common datum across adjoining patches. Verify compatible normals, intended scope and a shared edge of nonzero length before propagating alignment. Two patches touching at a corner or on opposite skins can deserve independent layouts.

## Try it

Run a ceramic stripe around two walls of a gallery. Rotate one test wall 30°. Compare centring a joint and centring a face on the feature wall. Measure the smallest remaining end pieces at both ends and around a niche. Carry the course height across the corner. When pitches differ, document where alignment resets.

## Check

In the delivered model, measure several joint centres and sample both sides of each at multiple heights. Check the count of repeats across a known distance, the visible face widths and the contrast at the final mip level. Inspect an oblique close-up and a full-room view.

[Coordinate transforms](https://pbr-book.org/4ed/Geometry_and_Transformations/Transformations) · [Three.js texture coordinates and filtering](https://threejs.org/docs/pages/Texture.html)
