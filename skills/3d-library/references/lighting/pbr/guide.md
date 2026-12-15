# Make materials respond to changing light

Before adjusting paint, confirm the object has sane normals, real-world scale, a known light and something to reflect. Compare a neutral diffuse patch, a rough dielectric and a polished metal in the same frame. A metal with a black environment can look black even with the right base colour.

Keep fixed illumination and reflections out of base colour. Map microstructure to roughness, small directional relief to normals, and chips that affect the silhouette to geometry. Treat bare metal as metallic and clay, paint, dust and rust as dielectrics. For painted metal, reveal the bare substrate with an exposure mask. A clear glaze over a coloured substrate can justify a coat layer if supported by the target.

## Try it

Give a tiled counter one continuous glaze texture under even light. Use physical tile pitch to derive per-tile IDs, joint distance and small colour variations. Make the grout rough and slightly lower, tilt the normal along chipped edges and correlate wetness with depressions. Protect the joint pattern from aliasing when it falls below a pixel. Compare a dry patch and a wet patch under one bright window.

## Check

Orbit from normal incidence to a grazing angle, then move the light at a fixed camera. Highlights should travel while pigment remains attached. Inspect each map alone. If recessed detail appears raised, check tangent basis, mirrored UVs and the normal map’s Y convention. Check roughness against a broad reflection before increasing light power.

[Physically based materials](https://dev.epicgames.com/documentation/en-us/unreal-engine/physically-based-materials-in-unreal-engine) · [Fresnel](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-fresnel-in-your-unreal-engine-materials) · [MeshStandardMaterial](https://threejs.org/docs/pages/MeshStandardMaterial.html) · [Environment filtering](https://threejs.org/docs/pages/PMREMGenerator.html)
