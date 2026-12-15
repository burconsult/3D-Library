// node tools/check-kinetic.cjs NEW_DIRECTORY [--sequence] [--webgl]
// Tested with three 0.187.0, playwright 1.65.2 and full Chromium.
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const { chromium } = require('playwright');

// No server. Only serve these local modules, even if an import changes.
const origin = 'http://127.0.0.1:8917';
function resources() {
  const root = path.resolve(path.dirname(require.resolve('three')), '..');
  const files = new Map([['/', { contentType: 'text/html', body: `<!doctype html>
    <link rel="icon" href="data:,"><script type="importmap">{"imports":{
      "three":"/build/three.webgpu.js", "three/webgpu":"/build/three.webgpu.js",
      "three/tsl":"/build/three.tsl.js", "three/addons/":"/examples/jsm/"
    }}</script><body>` }]]);
  for (const file of ['build/three.webgpu.js', 'build/three.core.js', 'build/three.tsl.js',
    'examples/jsm/geometries/RoundedBoxGeometry.js', 'examples/jsm/environments/RoomEnvironment.js',
    'examples/jsm/utils/BufferGeometryUtils.js',
    'examples/jsm/tsl/display/BloomNode.js', 'examples/jsm/tsl/display/GTAONode.js',
    'examples/jsm/tsl/display/DepthOfFieldNode.js', 'examples/jsm/tsl/display/GaussianBlurNode.js']) {
    files.set('/' + file, { contentType: 'text/javascript', body: fs.readFileSync(path.join(root, file)) });
  }
  for (const file of ['scene.mjs', 'motion.mjs']) {
    files.set('/' + file, { contentType: 'text/javascript',
      body: fs.readFileSync(path.join(__dirname, '../examples/kinetic', file)) });
  }
  return files;
}

async function setup(forceWebGL) {
  const T = await import('three/webgpu');
  const { createKinetic } = await import('/scene.mjs');
  const { duration } = await import('/motion.mjs');
  const renderer = new T.WebGPURenderer({ antialias: true, forceWebGL });
  await renderer.init();
  const context = renderer.getContext().constructor.name;
  const native = renderer.backend.isWebGPUBackend && context === 'GPUCanvasContext';
  if (!native && context !== 'WebGL2RenderingContext') throw Error('Unknown graphics context ' + context);
  const backend = native ? 'WebGPU' : forceWebGL ? 'WebGL2-forced' : 'WebGL2-fallback';
  // Supersample to keep the thin highlights stable as they travel along the bevels.
  renderer.setPixelRatio(2);
  renderer.setSize(innerWidth, innerHeight);
  renderer.toneMapping = T.ACESFilmicToneMapping;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = T.PCFShadowMap;
  document.body.append(renderer.domElement);
  const { scene, camera, seek, pipeline } = createKinetic(renderer, innerWidth / innerHeight);
  // Let the lens pass allocate its intermediate textures before recording frame zero.
  seek(0);
  pipeline.render();
  const canvas = document.createElement('canvas');
  canvas.width = innerWidth;
  canvas.height = innerHeight;
  const ctx = canvas.getContext('2d');
  // Read within the same task, before the browser clears the drawing buffer.
  window.capture = seconds => {
    seek(seconds);
    pipeline.render();
    const pose = [camera.matrixWorld.toArray(), camera.projectionMatrix.toArray(), ...scene.children.map(o => o.matrixWorld.toArray())];
    ctx.drawImage(renderer.domElement, 0, 0, canvas.width, canvas.height);
    return { pose, data: canvas.toDataURL().split(',')[1] };
  };
  return { three: T.REVISION, backend, context, duration, width: innerWidth, height: innerHeight,
    pixelRatio: renderer.getPixelRatio() };
}

// Bound each frame independently, including device initialization.
async function timed(promise) {
  let timeout;
  try {
    return await Promise.race([promise, new Promise((_, reject) => {
      timeout = setTimeout(() => reject(Error('Render timed out')), 30000);
    })]);
  } finally {
    clearTimeout(timeout);
  }
}

async function main() {
  const [output, ...flags] = process.argv.slice(2);
  if (!output || output.startsWith('--') || flags.some(f => !['--sequence', '--webgl'].includes(f))) {
    throw Error('Usage: node tools/check-kinetic.cjs NEW_DIRECTORY [--sequence] [--webgl]');
  }
  const files = resources();
  fs.mkdirSync(output);
  const browser = await chromium.launch({ channel: 'chromium', headless: true });
  try {
    const page = await browser.newPage({ viewport: { width: 1280, height: 720 }, serviceWorkers: 'block' });
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    page.on('console', msg => { if (msg.type() === 'error') errors.push(msg.text()); });
    page.on('requestfailed', request => errors.push('Failed ' + request.url()));
    await page.route('**/*', route => {
      const url = new URL(route.request().url());
      const file = url.origin === origin && files.get(url.pathname);
      return file ? route.fulfill(file) : route.abort();
    });
    await page.goto(origin);
    const report = await timed(page.evaluate(setup, flags.includes('--webgl')));
    const fps = 24;
    const count = fps * report.duration;
    const step = flags.includes('--sequence') ? 1 : count / 4;
    const capture = frame => timed(page.evaluate(seconds => window.capture(seconds), frame / fps));
    const references = new Map();
    let previous;
    for (let frame = 0; frame < count; frame += step) {
      const shot = await capture(frame);
      if (errors.length) throw Error(errors.join('\n'));
      assert(shot.data && shot.data !== previous, 'Missing or frozen frame ' + frame);
      fs.writeFileSync(path.join(output, `frame-${String(frame).padStart(4, '0')}.png`), shot.data, 'base64');
      if (frame === 0 || frame === count / 4) references.set(frame, shot);
      previous = shot.data;
    }
    const first = references.get(0).pose;
    const quarter = references.get(count / 4).pose;
    assert.notDeepEqual(first[0], quarter[0], 'Camera did not move');
    assert.notDeepEqual(first.slice(2), quarter.slice(2), 'Sculpture did not move');
    for (const [frame, reference] of references) {
      const repeat = await capture(frame);
      assert.deepEqual(repeat.pose, reference.pose);
      assert(repeat.data === reference.data, 'Pixels changed after seeking to frame ' + frame);
    }
    if (errors.length) throw Error(errors.join('\n'));
    Object.assign(report, { chromium: browser.version(), fps, frames: count / step, step, repeatedFrames: [...references.keys()] });
    fs.writeFileSync(path.join(output, 'report.json'), JSON.stringify(report, null, 2) + '\n');
    console.log(JSON.stringify(report));
  } finally {
    await browser.close();
  }
}
main().catch(error => { console.error(error); process.exitCode = 1; });
