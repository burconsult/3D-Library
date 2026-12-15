# Modular buildings

Use a repeatable kit when a building needs to survive a floor plan change, a close approach or a reverse view. Keep the dimensions of the structure separate from the projection of details such as sills.

- Establish the scene units, finished floor height, wall reference line and a positive direction along each wall. Keep measured dimensions distinct from estimates. Give each straight module an origin at the same lower corner and an explicit length.
- Draw the opening in section. Model its depth, reveals, threshold and the wall beyond. Give one piece responsibility for each corner, jamb and floor edge. An adjacent module duplicating that edge can cause flicker.
- In Blender use linked duplicates for repeated bays that need independent transforms. Use fixed spacing in an Array when an entire run changes together. Relative spacing can drift when a decorative part changes the bounding box. Give a unique bay its own mesh before editing it.

## Try it

Fill a 12 m gallery with four 3 m bays starting at 0, 3, 6 and 9 m. Swap the second bay for a 1.8 m centred doorway. Its clear edges should be at 3.6 and 5.4 m along the wall. Add a projecting cornice and check those coordinates again.

## Check

Cut a horizontal section through the doorway. Inspect both jambs and the corner return for gaps or doubled faces. Look back through the opening at eye level and at floor height. In a walkable build also test the clear width against the actual collision shape.

[Blender linked duplicates](https://docs.blender.org/manual/en/4.4/scene_layout/object/editing/duplicate_linked.html) · [Array spacing](https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/array.html)
