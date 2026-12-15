# Keep a physical part identifiable after conversion

Use a source model identifier plus occurrence ID to track a physical item across exports. Keep the source revision alongside this key so an old selection can be rechecked. A shared mesh identifies reusable geometry. It cannot tell which installed copy should change. For IFC, distinguish an occurrence’s GlobalId from its type, representation items and individual material regions. Investigate duplicate keys before joining a schedule.

Build a small correspondence table from source occurrence to representation item, destination node or instance and primitive or face range. A single occurrence can split by material. Several occurrences can share one draw. Keep the reverse lookup after batching and rebuild it after topology changes. Keep sensitive attributes in a local lookup when the viewer needs only an opaque ID.

For a replacement, record which original regions it covers. Preserve the master and make visibility changes reversible in the working version. Reconcile the full scene against that record after loading neighbouring spaces. An omitted node in a lightweight preview is weak evidence for deleting a whole assembly.

## Try it

Two bays share a display-case mesh. Replace one glass shelf with a wood shelf while keeping the supports, second bay and existing selection IDs. Make only the affected assignment independent. Load the full building again and look for a second shelf occupying the same space.

## Check

Pick each occurrence from two views. Resolve every expected key to its visible pieces or an explicit omission. Compare world bounds and part counts individually. Reopen the delivery file, change the order of the draw groups and verify that selecting the wood shelf still resolves to the same occurrence.

[IfcOpenShell element relationships](https://docs.ifcopenshell.org/autoapi/ifcopenshell/util/element/index.html) · [Geometry processing](https://docs.ifcopenshell.org/ifcopenshell-python/geometry_processing.html) · [Three.js geometry groups](https://threejs.org/docs/pages/BufferGeometry.html)
