# Calibrate a C++ path tracer

Choose the quantity at the receiving surface. A diffuse lightmap can store irradiance `E`, irradiance divided by π, or already shaded outgoing radiance. Write that choice into the file metadata. For a Lambertian surface with linear reflectance `ρ`, outgoing radiance is `ρ E / π`. Under constant unit incoming radiance over an unobstructed hemisphere, expect `E = π` and outgoing radiance `ρ`.

For a sampled scattering direction multiply the running path weight by `f × |n·wi| / pdf`, using a density per solid angle. A cosine-weighted diffuse sample cancels to `ρ`. For direct lighting, include the light selection probability. If sampling an area emitter by area, convert densities to the same measure before combining light and scattering samples with multiple importance sampling. Count each path once. Treat ideal point or directional lights separately from finite emitters. If terminating paths by Russian roulette, divide surviving weights by the survival probability.

## Try it

From this guide's directory, run the [C++17 numerical reference](transport.cpp) with a local compiler. For a unit direction `(x, y, z)` above a +Z surface, the four incident fields are `1`, `z`, `x²` and a unit sky visible only where `z ≥ 0.5`. Both uniform and cosine-weighted grids should recover the analytic irradiance within 0.000001.

```sh
out=$(mktemp -d) && c++ -std=c++17 -O2 transport.cpp -o "$out/transport" && "$out/transport"
```

## Check

Compare your integrator's linear outputs against the printed values before exposure or denoising. A factor of π suggests a unit mismatch. Agreement for a flat sky but a bias near the horizon points to the angular weights. The fixture checks one diffuse interaction. Test multiple bounces separately in a box with a coloured side wall, comparing direct and indirect contributions at fixed exposure.

## Sources

[PBRT diffuse reflection](https://pbr-book.org/4ed/Reflection_Models/Diffuse_Reflection) · [Path sampling and weighting](https://pbr-book.org/4ed/Light_Transport_I_Surface_Reflection/A_Better_Path_Tracer) · [PBRT v4 implementation](https://github.com/mmp/pbrt-v4)
