# Raw WebGPU render pipeline

Use this for direct device, command and resource control. If an engine owns the GPU canvas, work through its integration points. For a WebGL fallback, choose the backend before acquiring a [canvas context](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/getContext) or use a fresh canvas when changing context type.

In a secure context, check `navigator.gpu`, handle a missing adapter and catch device request failures. Request only required features and limits after inspecting the adapter. Configure the canvas with the device and preferred canvas format. Match the render pipeline’s colour targets, depth format and sample count to the attachments. Keep multisample colour storage separate from its single-sample resolve destination.

Name resources. During setup inspect shader compilation messages, capture validation errors with paired error scopes and handle pipeline creation failures. On each frame obtain the current canvas texture, encode the pass, end it, finish the encoder and submit. Recreate size-dependent depth and multisample attachments when the physical canvas size changes.

Subscribe to `device.lost`. Stop stale callbacks. For unexpected loss, reacquire an adapter and device and rebuild every device-bound resource from retained descriptors and CPU data. Keep a bounded recovery path. Deliberate shutdown should stay shut down.

## Try it

Clear to a distinct colour. Then draw one asymmetric triangle using the vertex index alone. Add a vertex buffer, camera binding and depth test one at a time. If the clear remains but geometry vanishes, inspect the last change first.

## Check

Resize from a narrow to a wide canvas. Verify edges, depth ordering and a clean validation log. Exercise missing-adapter and failed-device paths. Test unexpected loss with a controlled mock and distinguish it from deliberate device destruction.

## Sources

[WebGPU API](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU_API) · [WebGPU specification](https://www.w3.org/TR/webgpu/) · [Error scopes](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/pushErrorScope) · [Device loss](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/lost)
