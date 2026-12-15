# Reproduce a rendering fault on a route

Convert “it flashes near the door” into a camera path with an expected invariant. Save a world pose, projection parameters, movement direction, seed, scene version, backend, drawing-buffer size, time and quality settings. For a simulation capture, include body state and replay inputs at a fixed tick. For a visibility defect, set camera poses directly. A screenshot alone loses the direction of travel.

Freeze exposure, simulation, grain, jitter and idle motion for the first comparison. Let assets, shader compilation and temporal histories reach the same state on each run. A page load event does not imply that a canvas has rendered the desired frame. Expose a ready signal in a local test build after the scene renders, then use Playwright or a project capture harness.

## Try it

Capture two poses flanking a visibility boundary, looking into the same room. Choose a distance small enough for negligible projected movement at the relevant depth but large enough to survive coordinate precision. Repeat facing out. Log the active cell, visible object IDs, light list, exposure and reflection camera. Check a difference image in an area away from silhouettes. Hide the mirror pass, then the fog, one change per capture.

## Check

Measure normal variation from repeated identical poses before setting a threshold. Compare the fraction and location of changed pixels. Tiny highlights and a room-wide brightness step need different diagnoses. Keep a failing pair and the corrected pair. Repeat with temporal effects restored and test the path forward and backward. Compare different devices using visual landmarks and tolerance ranges.

[Afterlight’s doorway regression](https://developers.openai.com/blog/building-afterlight-with-astra) · [Playwright screenshots](https://playwright.dev/docs/screenshots) · [Visual comparisons](https://playwright.dev/docs/test-snapshots)
