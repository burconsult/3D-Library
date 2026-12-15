# Stable variation in Geometry Nodes

Use instances for repeated geometry. Decide which features have fixed positions and which can vary. Keep the authored pieces, surface mask, candidate points and variant selection inspectable separately.

1. Place each source origin where the piece should touch the surface and give all variants the same local up axis. Check one instance on a sloped surface before distributing hundreds.
2. Give each candidate a persistent integer ID before filtering. A point index can change after deletion or sorting. Use the ID input of Random Value to choose a variant, twist and size with distinct seeds. Keep the variant order stable.
3. Connect separate variants to Instance on Points with Pick Instances enabled. Align each piece to the surface and twist around its local up axis. Keep the instances until a downstream mesh operation or the chosen exporter requires real geometry. Test that conversion on a subset.

## Try it

Lay roof slates in offset rows on a shed. For a grid with fewer than 1,000 columns, use `1000 × row + column` as the ID. Reserve an opening for a skylight by excluding points after assigning IDs. Keep slate dimensions consistent and vary the choice of chipped edge.

## Check

Expand the opening by one slate. Compare the IDs, variant choices and rotations of several surviving neighbours. Their appearance should stay fixed. Inspect a side view for hovering edges and intersecting rows. Check the exported count and memory cost before converting the whole roof.

[Instance on Points](https://docs.blender.org/manual/en/latest/modeling/geometry_nodes/instances/instance_on_points.html) · [Random Value](https://docs.blender.org/manual/en/5.3/modeling/geometry_nodes/utilities/random_value.html) · [Instance memory and realization](https://docs.blender.org/manual/en/latest/modeling/geometry_nodes/instances.html)
