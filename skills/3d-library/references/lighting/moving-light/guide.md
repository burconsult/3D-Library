# A moving beam, its bounce and the air

First establish a shadowed spot with plausible falloff. Separate the directly lit surface, the illuminated medium and nearby diffuse spill. Make each independently visible for diagnosis. For a small prop, a restrained hit-point light can sell the interaction. Place it just outside the surface along the normal, tint by diffuse reflectance, attenuate with the incident light and check visibility to receivers. A light with no occlusion test can illuminate a sealed room.

For a larger beam, render a low-resolution depth, normal and reflected-flux view from the light. Reconstruct patches in one space. Weight samples by represented area, orientation, visibility and distance. Clamp pathological near-field contributions and compare against a reference. Filter across compatible surfaces only. Reject stale history on motion, occlusion or a cut. This is an approximation of one bounce.

Integrate haze only along the visible ray inside the cone. Respect opaque depth and shadowing at the sample. Account for both in-scattering and extinction. A glow over the entire frame hides the interaction.

## Try it

Sweep the beam across adjacent red clay and white plaster panels. Place a neutral card just outside the cone, plus another behind an opaque divider. Keep direct exposure fixed. Inspect spill and volume separately.

## Check

The visible card should pick up a warmer cast near the clay. The hidden card should stay dark. Turn rapidly, leave the room, switch the lamp off and look for lag or a lingering grid. Keep surface detail readable through the haze. Measure GPU cost with the secondary pass disabled and enabled.

[Afterlight flashlight](https://developers.openai.com/blog/building-afterlight-with-astra) · [PBRT volume scattering](https://www.pbr-book.org/4ed/Volume_Scattering/Volume_Scattering_Processes)
