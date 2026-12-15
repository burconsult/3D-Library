# Build real geometry from parameters

Start in code when the object can be described by sections, paths, repetition or physical constraints. Write dimensions in one unit system. Derive attachment points, collision proxies and material coordinates from the same dimensions. Keep a small set of semantic parameters editable.

| Shape | Construction | Common fault |
| --- | --- | --- |
| Moulding or pierced plate | Extrude a closed profile with holes | A bevel closes narrow gaps or cuts through a corner. |
| Turned vessel or finial | Revolve a radius and height profile | The lip has no thickness or the underside faces inward. |
| Cable, hose or handrail | Sweep along a curve with a stable local frame | Sections twist at inflections or lose contact at anchors. |
| Truss, louvers or repeated fins | Share a prototype and instance transforms | One huge batch defeats culling or hides individual selection. |

Choose segment count from the closest silhouette. Use distance along the curve for texture coordinates so a nonuniform parameterization does not stretch the finish. Keep procedural variation tied to stable object IDs. Reserve empty space for moving parts.

## Try it

Build a wave sculpture from one ribbed brass fin. Derive its pivot and axle from the same profile. Index the moving copies along an arc. Delay each rotation by distance along the arc divided by wave speed. Drive every pose directly from the [shot clock](../timeline/guide.md). Skip a modelling round trip while the form remains easy to describe.

## Check

Change the count and spacing. Inspect the closest pair at maximum swing, the back faces, edge thickness, cast shadows and reflections. Compare the same timestamp after a resize and after a seek. Profile before substituting a compute pipeline for ordinary instance transforms.

[ExtrudeGeometry](https://threejs.org/docs/pages/ExtrudeGeometry.html) · [LatheGeometry](https://threejs.org/docs/pages/LatheGeometry.html) · [TubeGeometry](https://threejs.org/docs/pages/TubeGeometry.html) · [InstancedMesh](https://threejs.org/docs/pages/InstancedMesh.html)
