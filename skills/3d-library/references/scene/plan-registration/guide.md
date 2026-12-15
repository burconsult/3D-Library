# Calibrate a plan and test it from another view

First read the extension lines on the drawing. Identify the endpoints of each dimension. Clear passage, structural opening, outer frame and moving leaf can give four different widths at one door. Separate labels and drawn symbols from visible objects. Keep uncertain measurements as alternatives until a section, second view or site measurement resolves them.

Work in the original pixel grid. Record any crop, rotation, resampling or perspective correction. For a flat scan, a verified length `L` spanning `p` pixels gives a scale of `L/p`. If the span uncertainty is `e` pixels with `0 ≤ e < p`, its possible scale runs from `L/(p+e)` to `L/(p−e)`. Test an independent length on the other axis. Check for non-uniform scaling or paper distortion before resizing the building.

For an oblique photo of a flat drawing, rectify using known points on that plane. Wall tops and floor contacts in a photograph of a real room sit at different depths. Use a camera model there.

## Try it

A measured 6 m baseline spans 1,200 px, suggesting 5 mm/px. An independent 4 m span runs 760 px vertically, implying about 5.26 mm/px. Trace the two dimension endpoints and check the scan’s resize history. Averaging the scales could hide an error that grows towards the far wall.

## Check

Reserve an unused dimension and an independent image landmark. Fit the plan and camera without them, project the landmark and measure both discrepancies at the original resolution. A close image fit can still conceal a wrong distance. Preserve supplied model coordinates when a sketch conflicts and flag the discrepancy.

[OpenCV geometric transformations](https://docs.opencv.org/4.x/da/d54/group__imgproc__transform.html) · [Calibration and projection](https://docs.opencv.org/4.x/d9/d0c/group__calib3d.html)
