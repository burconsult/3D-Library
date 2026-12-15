# Trace colour from texture to display

List the meaning, transfer function and numeric range of each input and intermediate. In a typical Three.js pipeline, annotate sRGB base colour and emissive artwork as colour. Preserve normal, roughness, metallic, occlusion and depth data as numeric inputs. Use the encoding declared for baked illumination and environment maps. Let format-aware loaders handle their mappings before adding overrides.

Perform lighting and blending in the chosen linear working space. Keep values above one in a suitable intermediate. Apply the intended exposure, tone mapping and output conversion once each. With post-processing, inspect the final output pass and any custom shader for duplicate transforms. Debug using a neutral ramp before changing material parameters.

## Try it

Render a matte white tile beside a sharp glint. Include linear test values 0.18, 1 and 4 before the display transform. In SDR, preserve the difference between the tile and highlight through the tone curve. For extended WebGPU output, verify browser, device and screen support. Check canvas configuration such as `rgba16float` with `toneMapping.mode` set to `extended`, plus the expected output colour space. Keep an SDR path. An HDR environment or float target alone says nothing about emitted display luminance.

## Check

Lock exposure and compare the linear buffer to final output. An sRGB 0.5 sample decodes to roughly 0.214 in linear sRGB. A roughness sample of 0.5 should remain 0.5. Test adaptation separately by turning between bright and dark views. Verify extended highlights on appropriate hardware and label SDR captures accordingly.

[Three.js colour management](https://threejs.org/manual/pages/color-management.html) · [OutputPass](https://threejs.org/docs/pages/OutputPass.html) · [WebGPU canvas configuration](https://developer.mozilla.org/en-US/docs/Web/API/GPUCanvasContext/configure) · [HDR canvas example](https://developer.chrome.com/blog/new-in-webgpu-129)
