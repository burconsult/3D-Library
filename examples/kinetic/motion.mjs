// Geometry and timing shared by the renderer and the score. Metres, radians, seconds.
export const duration = 6;
export const vaneCount = 39;
export const axleHeight = 2.25;
export const target = [0, 1.8, 0];
const phase = seconds => 2 * Math.PI * (seconds % duration) / duration;
export const vaneX = i => (i - (vaneCount - 1) / 2) * 0.16;
export const angleAt = (i, seconds) => phase(seconds) - i * 0.19 + 0.8;

export function eyeAt(seconds) {
  const t = phase(seconds);
  const yaw = 0.53 + 0.22 * Math.sin(t);
  const distance = 11.8 + Math.cos(t);
  return [distance * Math.sin(yaw), 3.55 + Math.cos(t), distance * Math.cos(yaw)];
}
