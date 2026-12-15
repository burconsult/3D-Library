// node tools/check-courtyard.cjs examples/courtyard.glb /path/to/new-evidence
// Local dependencies tested with three 0.187.0, playwright 1.65.2 and full Chromium.
// Checks this fixture's geometry, draw counts and framing. No Cycles or GI comparison.
const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('playwright');

// Playwright fulfills every allowed request from memory. No listening socket or file server.
const origin = 'http://127.0.0.1:8917';
function assets(input) {
  const glb = fs.readFileSync(input);
  if (glb.length < 20 || glb.toString('latin1', 0, 4) !== 'glTF' || glb.readUInt32LE(4) !== 2 ||
      glb.readUInt32LE(8) !== glb.length || glb.toString('latin1', 16, 20) !== 'JSON') {
    throw Error('Expected a GLB 2.0 file');
  }
  const doc = JSON.parse(glb.toString('utf8', 20, 20 + glb.readUInt32LE(12)));
  if (doc.buffers?.length !== 1 || doc.buffers[0].uri || doc.images?.length ||
      doc.meshes?.length !== 19 || doc.nodes?.length !== 21) throw Error('Expected the courtyard fixture');
  const files = new Map([['/courtyard.glb', { body: glb, contentType: 'model/gltf-binary' }]]);
  const root = path.resolve(path.dirname(require.resolve('three')), '..');
  for (const name of [
    'build/three.module.js', 'build/three.core.js', 'build/three.webgpu.js', 'build/three.tsl.js',
    'examples/jsm/loaders/GLTFLoader.js', 'examples/jsm/utils/BufferGeometryUtils.js',
    'examples/jsm/utils/SkeletonUtils.js'
  ]) {
    files.set('/' + name, { body: fs.readFileSync(path.join(root, name)), contentType: 'text/javascript' });
  }
  for (const mode of ['module', 'webgpu']) {
    files.set('/' + mode, { contentType: 'text/html', body: `<!doctype html>
      <link rel="icon" href="data:,"><style>body{margin:0}canvas{display:block}</style>
      <script type="importmap">{"imports":{"three":"/build/three.${mode}.js"}}</script><body>` });
  }
  return files;
}

// Executed inside a fresh page per renderer. The GLB on disk stays unchanged.
async function render(gpu) {
  const T = await import('three');
  const { GLTFLoader } = await import('/examples/jsm/loaders/GLTFLoader.js');
  const scene = new T.Scene();
  scene.add((await new GLTFLoader().loadAsync('/courtyard.glb')).scene);
  scene.updateMatrixWorld(true);
  const camera = scene.getObjectByName('Camera');
  const sun = scene.getObjectByName('Sun');
  const materials = new Set();
  let meshes = 0, vertices = 0, triangles = 0;
  scene.traverse(o => {
    if (!o.isMesh) return;
    o.castShadow = o.receiveShadow = true;
    meshes++;
    materials.add(o.material);
    vertices += o.geometry.attributes.position.count;
    triangles += (o.geometry.index ?? o.geometry.attributes.position).count / 3;
  });
  const counts = { meshes, materials: materials.size, vertices, triangles };
  if (!camera?.isPerspectiveCamera || !sun?.isDirectionalLight || meshes !== 19 ||
      materials.size !== 8 || vertices !== 147760 || triangles !== 96776) {
    throw Error('Unexpected courtyard camera, sun or geometry ' + JSON.stringify(counts));
  }

  const renderer = gpu ? new T.WebGPURenderer({ antialias: true }) : new T.WebGLRenderer({ antialias: true });
  if (gpu) await renderer.init();
  const context = renderer.getContext().constructor.name;
  const native = gpu && renderer.backend.isWebGPUBackend && context === 'GPUCanvasContext';
  if (!native && context !== 'WebGL2RenderingContext') throw Error('Unexpected context ' + context);
  const backend = native ? 'WebGPU' : gpu ? 'WebGL2-fallback' : 'WebGL2';
  renderer.setSize(1200, 800);
  renderer.toneMapping = T.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.05;
  renderer.shadowMap.type = T.PCFShadowMap;
  document.body.append(renderer.domElement);

  // Preserve the directional light's aim, center its shadow frustum and add a modest fill.
  const direction = sun.getWorldPosition(new T.Vector3()).sub(sun.target.getWorldPosition(new T.Vector3()));
  sun.target = new T.Object3D();
  scene.add(sun.target, sun);
  sun.position.copy(direction).setLength(14);
  sun.intensity /= 100;
  sun.castShadow = true;
  Object.assign(sun.shadow.camera, { left: -10, right: 10, top: 10, bottom: -10, near: 0.1, far: 36 });
  sun.shadow.camera.updateProjectionMatrix();
  sun.shadow.mapSize.set(2048, 2048);
  sun.shadow.bias = -0.00008;
  sun.shadow.normalBias = 0.008;
  scene.background = new T.Color(0xd6e4ea);
  scene.add(new T.HemisphereLight(0xf4f8ff, 0xffbe92, 1.05));

  const report = { renderer: renderer.constructor.name, backend, context, three: T.REVISION, ...counts };
  renderer.info.autoReset = false;
  for (const shadows of [false, true]) {
    renderer.shadowMap.enabled = shadows;
    for (const material of materials) material.needsUpdate = true;
    renderer.info.reset();
    renderer.render(scene, camera);
    const info = renderer.info.render;
    const draws = { calls: info.drawCalls ?? info.calls, triangles: info.triangles };
    const passes = shadows ? 2 : 1;
    // WebGPURenderer adds a full-screen output triangle on both backends.
    if (draws.calls !== meshes * passes + Number(gpu) || draws.triangles !== triangles * passes + Number(gpu)) {
      throw Error('Unexpected draw counts ' + JSON.stringify(draws));
    }
    report[shadows ? 'withShadows' : 'withoutShadows'] = draws;
    await new Promise(requestAnimationFrame);
  }
  return report;
}

async function check(browser, files, mode, output) {
  const page = await browser.newPage({ viewport: { width: 1200, height: 800 }, serviceWorkers: 'block' });
  const errors = [];
  page.on('pageerror', error => errors.push(error.message));
  page.on('console', msg => { if (msg.type() === 'error') errors.push(msg.text()); });
  page.on('requestfailed', request => errors.push('Failed ' + request.url()));
  await page.route('**/*', route => {
    const url = new URL(route.request().url());
    const file = url.origin === origin && files.get(url.pathname);
    return file ? route.fulfill(file) : route.abort();
  });
  // Bound page.evaluate even if a graphics driver never resolves initialization.
  let timeout;
  try {
    await page.goto(origin + '/' + mode);
    const result = await Promise.race([
      page.evaluate(render, mode === 'webgpu'),
      new Promise((_, reject) => { timeout = setTimeout(() => reject(Error('Render timed out')), 30000); })
    ]);
    result.image = result.backend + '.png';
    const png = await page.screenshot({ path: path.join(output, result.image) });
    // Check a dark jar, sky visible through the second arch and a patch of plaster.
    const visible = await page.evaluate(async encoded => {
      const bytes = Uint8Array.from(atob(encoded), ch => ch.charCodeAt(0));
      const image = await createImageBitmap(new Blob([bytes], { type: 'image/png' }));
      const ctx = new OffscreenCanvas(1200, 800).getContext('2d');
      ctx.drawImage(image, 0, 0);
      const red = (x, y) => ctx.getImageData(x, y, 1, 1).data[0];
      return red(460, 445) < 70 && red(750, 260) > 180 && red(170, 280) > 90 && red(170, 280) < 180;
    }, png.toString('base64'));
    if (!visible) errors.push('Courtyard landmarks missing from ' + result.image);
    if (errors.length) throw Error(errors.join('\n'));
    console.log(JSON.stringify(result));
    return result;
  } finally {
    clearTimeout(timeout);
    await page.close();
  }
}

async function main() {
  const [input, output] = process.argv.slice(2);
  if (!input || !output || process.argv.length !== 4) throw Error('Usage: node tools/check-courtyard.cjs courtyard.glb NEW_DIRECTORY');
  const files = assets(input);
  fs.mkdirSync(output);
  const browser = await chromium.launch({ channel: 'chromium', headless: true });
  try {
    const report = { chromium: browser.version(), runs: [] };
    for (const mode of ['module', 'webgpu']) report.runs.push(await check(browser, files, mode, output));
    fs.writeFileSync(path.join(output, 'report.json'), JSON.stringify(report, null, 2) + '\n');
  } finally {
    await browser.close();
  }
}
main().catch(error => { console.error(error); process.exitCode = 1; });
