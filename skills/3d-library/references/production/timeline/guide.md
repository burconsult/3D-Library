# One clock for the camera, world and sound

Give the scene a seek operation such as `setTime(seconds)` and a separate draw operation. Read the frame index or playback clock once. Derive camera transforms, material uniforms, articulated poses and sound events from that same time origin. Let the wall clock decide how fast a preview runs. Keep it out of the pose calculation.

For periodic motion use an explicit phase, for example `angle = amplitude × sin(2π × frequency × t + phase)`. Derive variation from a seed and stable IDs. Evaluating the same instant twice must not advance a random stream, add another offset or fire an audio event twice.

Stateful motion needs more than a time uniform. Use fixed simulation ticks, reproducible input events, saved initial conditions and optional checkpoints containing all evolving state. Seek from a checkpoint at or before the earliest requested time and advance in order. Interpolate between ticks for fractional times. Reset or warm up history-based effects consistently. GPU ordering and floating-point differences can still affect repeatability across devices.

## Try it

Film a row of suspended pendulums. The pivot is fixed. For a length `L` and swing angle `θ` in a vertical plane, the bob offset in a Y-up scene is `(L sin θ, −L cos θ, 0)`. Use a shared phase function for the angle and the light reflected off the bob. Trigger a chime from a defined crossing direction, independent of preview speed.

The [Tide example](https://github.com/burconsult/3D-Library/tree/main/examples/kinetic) shares a motion module between the scene and a stereo synthesizer. The [capture harness](https://github.com/burconsult/3D-Library/blob/main/tools/check-kinetic.cjs) calls a seek function for each frame index and tests two out-of-order repeats.

## Check

Capture times 0, 2.5, 1 and 2.5 seconds. Compare both 2.5-second states, then compare frames on the same backend. Check rope length, camera orientation, temporal effects and event count. A stable seed alone cannot fix simulation code that integrates one step per draw.

[Fixed timesteps](https://gafferongames.com/post/fix_your_timestep/) · [Three.js AnimationMixer](https://threejs.org/docs/pages/AnimationMixer.html) · [Sampling interface](https://pbr-book.org/4ed/Sampling_and_Reconstruction/Sampling_Interface)
