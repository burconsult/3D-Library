# Synthesize stereo from 3D motion

Drive sound from the same transforms and event times as the picture. Use the actual listener position and orientation. For each source, compute the relative vector, distance and a direction in the camera frame. A simple horizontal pan `p` in [−1, 1] can use gains `cos((p+1)π/4)` and `sin((p+1)π/4)`. For a source directly overhead or at the listener, hold a stable centre instead of dividing by nearly zero. Use one spatialization path per voice.

Tie excitation to a cause. A rolling wheel suggests pulse spacing from distance travelled. A struck slat suggests a short impact followed by decaying partials. For a moving motor, estimate radial motion from changing distance. At speeds small compared with sound speed `c`, `f_heard ≈ f_source × (1 − distanceRate/c)`. Increasing distance lowers pitch. Avoid a second pitch correction if variable propagation delay already produces that effect. Integrate oscillator phase over samples to avoid discontinuities.

## Try it

A mechanical sculpture sweeps left to right. Generate a soft strike when a fin crosses a stop in one direction. Schedule each event at its precise crossing time, including between video frames. Use an offline audio buffer when exporting. Two seconds at 48 kHz require 96,000 samples per channel. Plan any reverb tail against the intended end time.

## Check

Listen with the picture and alone. A pan should reverse if the camera faces the other way. Check a mono fold-down, clipping, repeated seeks and the last event in the muxed file. For interactive playback also test the [room response](../../scene/spatial-audio/guide.md) and muted experience.

[OfflineAudioContext](https://developer.mozilla.org/en-US/docs/Web/API/OfflineAudioContext) · [PannerNode](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode) · [FFmpeg stream selection](https://ffmpeg.org/ffmpeg.html#Stream-selection)
