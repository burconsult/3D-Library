// Tide. Call seek(seconds) before each pipeline.render().
import * as T from 'three/webgpu';
import { color, mx_noise_float, positionLocal, positionWorld, pass, screenUV, smoothstep, uniform, vec4 } from 'three/tsl';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { toCreasedNormals } from 'three/addons/utils/BufferGeometryUtils.js';
import { ao } from 'three/addons/tsl/display/GTAONode.js';
import { dof } from 'three/addons/tsl/display/DepthOfFieldNode.js';
import { bloom } from 'three/addons/tsl/display/BloomNode.js';
import { angleAt, axleHeight, eyeAt, target, vaneCount, vaneX } from './motion.mjs';

const turn = 2 * Math.PI;

// The wide, rounded ends and drilled apertures both catch the key light.
function vane() {
  const outline = new T.Shape();
  outline.absarc(0, 1.22, 0.33, 0, Math.PI);
  outline.absarc(0, -1.22, 0.33, Math.PI, turn);
  for (const y of [-1.22, 1.22]) {
    const hole = new T.Path();
    hole.absarc(0, y, 0.17, 0, turn, true);
    outline.holes.push(hole);
  }
  return toCreasedNormals(new T.ExtrudeGeometry(outline, {
    depth: 0.056, bevelThickness: 0.027, bevelSize: 0.027, bevelSegments: 5, curveSegments: 20
  }).center().rotateY(Math.PI / 2));
}

function plaster(tint) {
  const material = new T.MeshStandardNodeMaterial({ roughness: 0.85 });
  const grain = mx_noise_float(positionWorld.mul(85), 0.09);
  material.colorNode = color(tint).mul(mx_noise_float(positionWorld.mul(2), 0.09, 1).add(grain));
  return material;
}

function brass(envMap) {
  const material = new T.MeshStandardNodeMaterial({ color: 0xffc57d, metalness: 0.94, envMap, envMapIntensity: 0.38 });
  // Unlike the wall, the grain must follow the moving part.
  material.roughnessNode = mx_noise_float(positionLocal.mul(110), 0.025, 0.25);
  return material;
}

export function createKinetic(renderer, aspect = 16 / 9) {
  const scene = new T.Scene();
  const camera = new T.PerspectiveCamera(29, aspect, 0.1, 50);
  // The reflection probe comes from a procedural studio, independent of the gallery.
  const room = new RoomEnvironment();
  const generator = new T.PMREMGenerator(renderer);
  scene.environment = generator.fromScene(room).texture;
  scene.environmentIntensity = 0.2;
  generator.dispose();
  room.dispose();

  function add(geometry, material, x, y, z) {
    const mesh = new T.Mesh(geometry, material);
    mesh.position.set(x, y, z);
    mesh.castShadow = mesh.receiveShadow = true;
    scene.add(mesh);
    return mesh;
  }
  function slab(material, x, y, z, width, height, depth, radius = 0.02) {
    return add(new RoundedBoxGeometry(width, height, depth, 2, radius), material, x, y, z);
  }

  const jade = plaster(0x155060);
  const stone = plaster(0xcebfa6);
  const gold = brass(scene.environment);
  const bronze = new T.MeshStandardMaterial({ color: 0x534234, metalness: 0.5 });
  const lacquer = new T.MeshStandardMaterial({ color: 0x85150a, roughness: 0.26 });
  slab(plaster(0x8e867b), 0, -0.1, 0, 60, 0.2, 60);
  slab(jade, 0, 5, -5, 60, 10, 0.6);
  for (let x = -25; x <= 12; x += 2.5) {
    slab(jade, x, 5, -4.5, 2.48, 10, 0.43);
  }
  for (let z = -2; z < 9; z += 2.6) add(new T.CylinderGeometry(0.65, 0.65, 10, 100), stone, -8.8, 5, z);
  slab(bronze, 0, 0.09, -4.25, 48, 0.18, 0.12);
  slab(gold, 0, 0.18, -4.25, 48, 0.03, 0.13);
  // Mullions behind the camera cast raking shadows onto the gallery.
  for (let z = 1.5; z < 16; z += 4.9) slab(stone, 10, 6, z, 0.5, 12, 1.8);
  slab(bronze, 0, 0.08, 0, 7.24, 0.16, 2.32);
  slab(stone, 0, 0.32, 0, 7.6, 0.32, 2.68);

  function hub(material, x, radius, length) {
    add(new T.CylinderGeometry(radius, radius, length, 64), material, x, axleHeight, 0).rotation.z = Math.PI / 2;
  }
  hub(bronze, 0, 0.09, 6.7);
  for (const x of [-3.3, 3.3]) {
    slab(bronze, x, 1.36, 0, 0.14, 1.78, 0.23);
    slab(gold, x, 0.53, 0, 0.32, 0.1, 0.5);
    hub(gold, x, 0.2, 0.22);
    hub(bronze, x, 0.17, 0.244);
    hub(lacquer, x, 0.125, 0.26);
    hub(gold, x, 0.045, 0.27);
  }
  const blade = vane();
  const rotors = Array.from({ length: vaneCount }, (_, i) => add(blade, gold, vaneX(i), axleHeight, 0));

  const sun = new T.DirectionalLight(0xffd7a1, 5.4);
  sun.position.set(12, 5, 5);
  sun.castShadow = true;
  sun.shadow.mapSize.set(4096, 4096);
  Object.assign(sun.shadow.camera, { left: -15, right: 15, top: 15, bottom: -15, near: 0.1, far: 42 });
  sun.shadow.camera.updateProjectionMatrix();
  sun.shadow.bias = -0.00008;
  sun.shadow.normalBias = 0.004;
  sun.shadow.radius = 3;
  scene.add(sun, new T.HemisphereLight(0x95deff, 0xffca92, 0.55));

  // Use the current depth buffer for contact shading. No previous frames are needed.
  const pipeline = new T.RenderPipeline(renderer);
  const beauty = pass(scene, camera);
  const occlusion = ao(beauty.getTextureNode('depth'), null, camera);
  occlusion.radius.value = 0.62;
  occlusion.samples.value = 48;
  const focus = uniform(0);
  const shaded = vec4(beauty.rgb.mul(occlusion.getTextureNode().r), 1);
  const lens = dof(shaded, beauty.getViewZNode(), focus, 6, 1);
  const glow = bloom(lens, 0.28, 0.46, 1.16);
  const vignette = smoothstep(0.1, 0.75, screenUV.sub(0.5).length()).mul(0.67).oneMinus();
  pipeline.outputNode = vec4(lens.rgb.add(glow.rgb).mul(vignette), 1);

  const subject = new T.Vector3(1, axleHeight, 0);
  function seek(seconds) {
    rotors.forEach((mesh, i) => { mesh.rotation.x = angleAt(i, seconds); });
    camera.position.set(...eyeAt(seconds));
    camera.lookAt(...target);
    focus.value = camera.position.distanceTo(subject);
  }
  return { scene, camera, seek, pipeline };
}
