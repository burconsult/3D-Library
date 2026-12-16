# Render a sequence without racing the browser clock

For a film deliverable, step the [scene clock](../timeline/guide.md) by frame index. Check the drawing buffer dimensions independently of the CSS size. Set the actual output resolution and wait for all scene inputs and each frame’s render or readback before capture. Stream or encode in bounded batches. One 3840 × 2160 RGBA32F sum buffer occupies about 127 MiB before depth, samples or other targets.

Choose the exposure interval explicitly. For frame `i` starting at `i/fps`, shutter fraction `s` and `N` equally spaced samples, evaluate `t = (i + s × (j + 0.5) / N) / fps` for `j = 0 … N−1`. Here the shutter opens at frame start. Use a centred interval instead when matching a different camera convention. Move everything, including the camera, to each subframe. Average scene-linear values before tone mapping or display conversion. Averaging ordinary screenshot PNGs will bias the result.

For optical depth of field, sample a lens disk and aim each ray at the corresponding point on the focus plane. A shifted raster camera needs a matching off-axis projection. Keep the chosen focus plane stationary across aperture samples. Disable conflicting temporal filters for the reference pass.

## Try it

For a shot going into an edit, distinguish the numbered files from the usable range. With six extra frames before the cut and numbering from zero, file 0006 is the first picture in the cut. Evaluate the motion six frames before its intended start for file 0000. A stateful simulation may need an earlier start to produce those frames. Supply the first usable frame, first excluded frame, frame rate and sync cue with the sequence.

At 24 fps a 180° shutter spans 1/48 s. Render a fast passing fin and a stationary rail. Compare one, four and eight temporal samples. With four samples per frame, two seconds require 48 output frames and 192 scene evaluations. A single still per frame remains a useful baseline for diagnosing timing.

For a contiguous sequence of display-ready, even-sized SDR frames beginning at zero and a matching stereo track, a local encoding trial can use the following commands. Keep a high-precision master when further grading is needed.

```sh
ffmpeg -n -framerate 24 -start_number 0 -i frame-%04d.png -i mix.wav \
  -map 0:v:0 -map 1:a:0 -c:v libx264 -crf 16 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -movflags +faststart preview.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,avg_frame_rate,nb_frames,duration,channels preview.mp4
```

## Check

Verify the first and last frame, numbering, duration, colour and audio start in the decoded result. Compare native-sized details for ghosting, incomplete loads and aliasing. Confirm the actual backend. A canvas resized from a smaller buffer is upscaled output.

[Camera and lens sampling](https://pbr-book.org/4ed/Cameras_and_Film/Projective_Camera_Models) · [Sampling and integration](https://pbr-book.org/4ed/Sampling_and_Reconstruction/Sampling_and_Integration) · [FFmpeg image sequences](https://ffmpeg.org/ffmpeg-formats.html#image2-1) · [ffprobe](https://ffmpeg.org/ffprobe.html)
