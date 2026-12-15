# Check a fitting against its mounting surface

Separate the visible envelope, mounting footprint, insertion depth, opening template and moving clearance. A product family name or outer bounding box cannot substitute for these. Confirm the dimensions and revision that actually describe the asset. Keep measured and assumed dimensions distinct.

Construct a local frame from the physical mounting face. Use its surface normal and a known edge for orientation. Project the boundary and any closed inner loops into that frame. Inspect a perpendicular section through the proposed insertion. A recess in a lower layer can look like a through-hole in plan. Check the underside and any supporting brackets. A nearby plane at the same height may belong to an unrelated object.

Place the asset rigidly from its mounting datum after unit conversion. Keep the model at physical scale. When a fitting misses the opening, report the conflicting dimensions or test another variant. Treat a visual proxy as provisional if the mounting template is unavailable.

## Try it

Place a round display dial in a sloping kiosk. The bezel spans 90 mm, the body spans 74 mm and the specified cutout is 76 mm. Check the body against the opening and the bezel against the remaining support. Sweep the lid and inspect clearance behind the panel.

## Check

Inspect front, side and underside views. Verify that the bezel bears on the panel, the body passes through every relevant layer and the moving lid clears the back of the fitting. Reload the model and confirm the mounting datum stayed fixed when the kiosk was rotated.

[Local placement transforms](https://docs.ifcopenshell.org/autoapi/ifcopenshell/util/placement/index.html) · [Hosts and openings](https://docs.ifcopenshell.org/autoapi/ifcopenshell/api/feature/add_feature/index.html) · [Transforming points and normals](https://pbr-book.org/4ed/Geometry_and_Transformations/Applying_Transformations)
