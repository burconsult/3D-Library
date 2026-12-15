# C++ scene transforms and ownership

When a model jumps on import or disappears after a reload, trace one mesh instance all the way from its source coordinates to its draw command.

Keep units, handedness, up axis, matrix convention and front face explicit at the import boundary. For column vectors, compose `world = parentWorld * local`. Transform positions with translation and directions without it. Under nonuniform scale, apply the inverse transpose of the linear part to normals and renormalize. Handle singular transforms before inversion. A negative determinant flips orientation. Check both face culling and tangent handedness on mirrored copies.

Separate the mesh owner from its instances. Store geometry once and give each instance a transform, material reference and stable mesh handle. A slot plus generation detects stale references when a slot is reused. Avoid retaining pointers into vectors that may grow. Give each native allocation one release path through RAII. For asynchronous rendering, let the owner enqueue retirement until the last GPU use completes while the device still exists.

## Try it

Build a hinged cabinet from one panel mesh. Place its pivot on the hinge using a parent node. Mirror the second door and apply unequal scale to the cabinet. Draw the local axes and bounds for each door.

## Check

Open both doors. The hinge edges should stay fixed, normals should remain perpendicular to their transformed tangents, and both fronts should be visible from outside. Remove one door, reload the other, then tear down the scene during a pending upload. Check stale handles and resource counts after completion.

## Sources

[PBRT on transforms](https://pbr-book.org/4ed/Geometry_and_Transformations/Applying_Transformations) · [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines) · [Filament scene example](https://github.com/google/filament#rendering-with-filament)
