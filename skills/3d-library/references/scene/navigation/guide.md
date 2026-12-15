# Walk, collide and switch cameras

Put movement on a body with a collision shape. Mount the eye at a local offset and add any head motion after solving the body. Choose radius, height, step and slope from the scale of the environment. Model stairs with a smooth collision ramp when individual steps only serve the image. Use simplified wall and floor colliders that leave actual gaps at openings.

Run simulation at a stable step. Accumulate real elapsed time, bound catch-up after stalls and interpolate the displayed pose. Resolve contact before counting stride distance. Project displacement onto the supporting surface, excluding teleports and platform motion. Keep decorative bob and roll optional. Apply camera ownership explicitly when switching between a guided move, free walk and orbit. Clear held inputs on lost focus or pointer unlock.

## Try it

Walk down a narrow stair into a gallery. Save a grounded body pose, orbit a pot, then return. If a door has closed in the meantime, resolve penetration or choose the nearest safe return location. Let escape, an on-screen control and keyboard focus return to the interface.

## Check

Run the route at 30 and 120 display frames per second. Compare travelled distances after equal simulated time. Push against a wall and listen for extra steps. Try grazing the jamb diagonally, walking under a beam, hiding the tab and releasing a movement key. Repeat with reduced motion.

[Rapier character controller](https://rapier.rs/docs/user_guides/javascript/character_controller/) · [Fix Your Timestep](https://gafferongames.com/post/fix_your_timestep/) · [Afterlight movement study](https://developers.openai.com/blog/building-afterlight-with-astra)
