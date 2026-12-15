# Which reflection belongs on the surface?

| Condition | Start with | Main failure to watch |
| --- | --- | --- |
| Rough indoor glaze | Local prefiltered environment probe | Wrong parallax near walls |
| Visible wet film on a floor | Mirrored view shared by coplanar patches | Extra scene pass and leakage under the plane |
| Small moving details already in frame | Screen-space trace with a probe fallback | Holes where rays leave the screen |
| Water deep enough to reveal a bottom | Separate reflected and transmitted views | Sampling foreground colour as underwater detail |

For a unit plane normal `n` and plane equation `n·x + d = 0`, reflect a point as `p − 2(n·p + d)n`. Reflect direction vectors with `d = 0`. Reconstruct the camera basis with the correct handedness, clip away the wrong half-space and exclude the reflector from its own pass. Re-evaluate visibility from the virtual camera. A door visible in reflection may be outside the main frustum. Restore the previous render target, viewport and pass state.

## Try it

Make two shallow wet patches share one reflection texture. Project it onto the floor, attenuate by Fresnel and roughness, and break it up with a small normal perturbation. Leave the underlying pattern legible face-on. For deeper water use the submerged travel distance to tint transmission. Reject displaced samples where the opaque depth belongs in front of the surface.

## Check

Strafe past a column and crouch. Compare the reflected landmark against the plane, including when it leaves the main view. Check a doorway and the image edges. If rectangular holes shimmer, hide coplanar floor geometry before tuning the shader. Profile the extra pass with both patches visible.

[Reflection probes](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/reflection_probes.html) · [Planar reflections](https://dev.epicgames.com/documentation/en-us/unreal-engine/planar-reflections-in-unreal-engine) · [Three.js Reflector](https://threejs.org/docs/pages/Reflector.html)
