// Original sonification for Tide. No samples or audio packages.
import { writeFileSync } from 'node:fs';
import { angleAt, axleHeight, duration, eyeAt, target, vaneCount, vaneX } from './motion.mjs';

const output = process.argv[2];
if (!output || process.argv.length !== 3) throw Error('Usage: node examples/kinetic/sound.mjs NEW.wav');
const rate = 48000, frames = duration * rate, tau = 2 * Math.PI;
const samples = new Float32Array(frames * 2);
const wrap = t => ((t % duration) + duration) % duration;

// Each vane makes one full turn per loop. Sound once when the upper aperture reaches maximum forward travel.
for (let i = 0; i < vaneCount; i++) {
  const time = wrap((Math.PI / 2 - angleAt(i, 0)) * duration / tau);
  if (Math.sin(angleAt(i, time)) < 0.999999) throw Error('Motion and strike timing diverged');
  const [x, y, z] = eyeAt(time);
  const dx = vaneX(i) - x, dy = axleHeight - y, dz = 1.22 - z;
  const distance = Math.hypot(dx, dy, dz);
  // Project onto the camera's horizontal right vector, then widen the stereo image gently.
  const rx = z - target[2], rz = target[0] - x;
  const pan = 1.8 * (dx * rx + dz * rz) / (Math.hypot(rx, rz) * distance);
  const theta = (1 + Math.max(-1, Math.min(1, pan))) * Math.PI / 4;
  const left = Math.cos(theta), right = Math.sin(theta);
  const pitch = 220 * 2 ** ([0, 7, 14, 12, 19, 16, 9, 7][i % 8] / 12);
  const start = Math.round(rate * time);
  for (let j = 0; j < rate * 2; j++) {
    const t = j / rate, phase = tau * pitch * t;
    const bell = Math.sin(phase) * Math.exp(-5*t)
      + 0.31 * Math.sin(2.01 * phase) * Math.exp(-9*t)
      + 0.17 * Math.sin(4.19 * phase) * Math.exp(-28*t);
    const value = (1 - Math.exp(-500*t)) * bell / distance;
    // Circular mixing lets strikes at the end ring into the next loop.
    const k = 2 * ((start + j) % frames);
    samples[k] += left * value;
    samples[k+1] += right * value;
  }
}

let peak = 0;
for (const v of samples) peak = Math.max(peak, Math.abs(v));
if (!Number.isFinite(peak) || peak === 0) throw Error('Invalid mix');
const wav = Buffer.alloc(44 + 2 * samples.length);
wav.write('RIFF', 0);
wav.writeUInt32LE(wav.length - 8, 4);
wav.write('WAVEfmt ', 8);
wav.writeUInt32LE(16, 16);
wav.writeUInt16LE(1, 20);
wav.writeUInt16LE(2, 22);
wav.writeUInt32LE(rate, 24);
wav.writeUInt32LE(rate * 4, 28);
wav.writeUInt16LE(4, 32);
wav.writeUInt16LE(16, 34);
wav.write('data', 36);
wav.writeUInt32LE(wav.length - 44, 40);
samples.forEach((v, i) => wav.writeInt16LE(Math.round(19000 * v / peak), 44 + 2*i));
writeFileSync(output, wav, { flag: 'wx' });
