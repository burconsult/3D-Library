# Organic shapes and retopology

When a sculpt needs a reusable mesh, decide early how it will move. A static carved figure may tolerate irregular triangles on a broad surface. A flexing joint needs edges that can spread on the outside and compress on the inside.

Block the subject as connected masses. Compare width and depth against the same landmark distances in front and side views. Turn the model halfway between those views to catch flat transitions. Keep the large contours legible at the delivery size before carving small creases.

Save the sculpt separately. Voxel remeshing can close narrow gaps, join nearby parts and change the vertex layout. Work on a copy before committing to UVs, skin weights or shape keys. Build a lighter surface over the sculpt, placing loops around moving openings and across bends. With Shrinkwrap, limit projection where thin forms approach each other. Inspect the far side for vertices snapped through a fold.

## Try it

Sculpt an original bird with folded wings. Record the beak tip, eye centre, breast line and tail root in profile. Rotate towards the front and check the width of the skull against the breast. Keep a wing that needs to open separate from the body during remeshing. Rebuild the shoulder to accommodate the lift.

## Check

Overlay both silhouettes from three angles. Test the wing at rest, halfway and fully raised. Look underneath for a welded seam, inverted faces or lost volume. Transfer feather detail after the low resolution mesh holds the pose.

[Blender remeshing and retopology](https://docs.blender.org/manual/en/5.3/modeling/meshes/retopology.html) · [Shrinkwrap projection](https://docs.blender.org/manual/en/5.3/modeling/modifiers/deform/shrinkwrap.html)
