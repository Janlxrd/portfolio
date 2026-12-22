"use client";

import { useEffect, useRef } from "react";

const size = 36;
const bayer = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5];

type Point = [x: number, y: number, z: number, nx: number, ny: number, nz: number];

function inside(x: number, y: number, z: number): boolean {
  if (Math.abs(z) > 3.5) return false;
  if (y >= -12 && y < -8) return x >= -4 && x <= 9;
  if (y >= -8 && y < 5) return x >= 2 && x <= 6;
  const radius = Math.hypot(x + 1, y - 5);
  return y >= 5 && radius <= 7 && radius >= 3;
}

function getPoints(): Point[] {
  const points: Point[] = [];
  const slope = (x: number, y: number, z: number, dx: number, dy: number, dz: number) =>
    Number(inside(x - dx, y - dy, z - dz)) - Number(inside(x + dx, y + dy, z + dz));

  for (let x = -10; x <= 10; x += 0.5) {
    for (let y = -12; y <= 13; y += 0.5) {
      for (let z = -3.5; z <= 3.5; z += 0.5) {
        if (!inside(x, y, z)) continue;
        const nx = slope(x, y, z, 0.5, 0, 0);
        const ny = slope(x, y, z, 0, 0.5, 0);
        const nz = slope(x, y, z, 0, 0, 0.5);
        const length = Math.hypot(nx, ny, nz);
        if (length) points.push([x, y, z, nx / length, ny / length, nz / length]);
      }
    }
  }

  return points;
}

function draw(context: CanvasRenderingContext2D, points: Point[], angle: number) {
  const depth = new Float32Array(size * size).fill(-99);
  const light = new Float32Array(size * size);
  const cos = Math.cos(angle);
  const sin = Math.sin(angle);

  for (const [x, y, z, nx, ny, nz] of points) {
    const i = Math.round(17.5 + y) * size + Math.round(17.5 + x * cos + z * sin);
    const d = z * cos - x * sin;
    if (d <= depth[i]) continue;
    depth[i] = d;
    light[i] = 0.3 + 0.75 * Math.max(0, (nx * cos + nz * sin) * -0.45 - ny * 0.5 + (nz * cos - nx * sin) * 0.74);
  }

  context.clearRect(0, 0, size, size);
  for (let i = 0; i < size * size; i++) {
    if (depth[i] === -99) continue;
    const x = i % size;
    const y = Math.floor(i / size);
    context.fillStyle = light[i] > (bayer[(y % 4) * 4 + (x % 4)] + 0.5) / 16 ? "#ff8ab5" : "#4d2435";
    context.fillRect(x, y, 1, 1);
  }
}

export function SpinningJ() {
  const canvas = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const context = canvas.current?.getContext("2d");
    if (!context) return;

    const points = getPoints();
    draw(context, points, -0.5);
    if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;

    let last = 0;
    let frame = requestAnimationFrame(function tick(time) {
      if (time - last > 80) {
        last = time;
        draw(context, points, Math.sin(time / 1600) * 0.9);
      }
      frame = requestAnimationFrame(tick);
    });

    return () => cancelAnimationFrame(frame);
  }, []);

  return <canvas ref={canvas} width={size} height={size} className="mark" aria-hidden="true" />;
}
