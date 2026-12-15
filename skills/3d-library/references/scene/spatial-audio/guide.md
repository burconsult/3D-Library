# Make a room audible

Use sound when it explains a place, a moving part or an off-screen event. Tie continuous loops to world-space sources. Update listener position, forward and up from the actual camera after parent transforms. Convert coordinates and distance units once. Keep UI sounds on a separate path. Start or resume a suspended Web Audio context from a user gesture, and handle denial or mute without blocking navigation.

A distance attenuator alone can make a machine behind a solid wall sound closer than an open door. Approximate the audible path through the nearest connected opening. Place an intermediate emitter there, attenuate for the full path and filter the obstructed direct path. Crossfade sends between room reverbs as the listener moves. Limit concurrent voices and stop obsolete loops on scene teardown.

## Try it

In an empty ceramics studio, run a fan beyond a partition. Use a steady low motor note, a faint rattle near the bearings and a short hard-room response. Trigger footsteps from successful ground travel. Let the fan guide the player towards an opening while a visible cue conveys the same route.

## Check

Walk towards the partition, turn in place, then cross the door slowly in both directions. Listen for abrupt pans, level doubling and cut-off tails. Record a walk and listen for masking by footsteps. Try muted audio, mono, pause, resume and a second visit. Keep system volume unchanged.

[Web Audio spatialization](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API/Web_audio_spatialization_basics) · [Room and footstep examples](https://developers.openai.com/blog/building-afterlight-with-astra)
