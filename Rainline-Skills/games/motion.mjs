// Normalized ground input with radial dead zone.
export function stick(x, z, dead = 0.1) {
  if (!(dead >= 0 && dead < 1)) throw new RangeError('dead zone');
  const radius = Math.hypot(x, z);
  if (radius <= dead) return [0, 0];
  const gain = (Math.min(radius, 1) - dead) / ((1 - dead) * radius);
  return [x * gain, z * gain];
}

// Lateral velocity in local coordinates. dt is measured in seconds.
export function grip(speed, dt, handbrake = false) {
  if (!(dt >= 0)) throw new RangeError('negative time');
  return speed * Math.exp(-(handbrake ? 1.5 : 8) * dt);
}

// Create a fresh resolver for each strike. Tick range is [start, end).
export function strike(start, end) {
  const touched = new Set();
  return (id, tick, blocked = false) => {
    if (tick < start || tick >= end || touched.has(id)) return 'none';
    touched.add(id);
    return blocked ? 'block' : 'hit';
  };
}
