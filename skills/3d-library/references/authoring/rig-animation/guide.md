# Rig deformation and contact

Choose where motion lives before keying. For a travelling character, establish whether the clip moves the root or the application moves an in-place cycle. Keep a separate motion path for testing the latter at its intended speed. Applying both translations creates sliding feet.

Place pivots in the rest pose and inspect the direction of each bend from two axes. Attach rigid props to their supporting bones. Use deform groups across flexible seams. After automatic weighting, isolate one joint at a time and look for influence on nearby, unrelated geometry.

If a destination cannot evaluate the controls or constraints, sample the evaluated motion into an export action on a copy. Verify that the baked pose plays with the original constraints disabled. Retain the editable control rig separately.

## Try it

Build an in-place walk covering 1.2 m over a one-second cycle. At 24 fps, put matching poses at frames 1 and 25. Advance a test parent by 0.05 m per frame. During a flat-foot plant the foot should move backwards relative to the parent by the same distance. During toe-off track the toe pivot separately.

## Check

Plot the planted contact in world space and inspect the two frames either side of lift-off. Scrub through the loop boundary for an extra held frame or a velocity jump. Play the exported clip twice and check its duration, root displacement and hand attachment. Watch for elbows collapsing under load.

[Blender armature weights](https://docs.blender.org/manual/en/5.0/animation/armatures/skinning/parenting.html) · [Bake Action](https://docs.blender.org/manual/en/5.3/editors/nla/editing/strip.html)
