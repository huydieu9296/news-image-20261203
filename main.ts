// news-image-20261203-v2 — "THE WORLD TODAY", Thursday 3 December 2026.
//
// The entry is a newspaper front page summing up the day's world news. The
// finished picture ships in this repository as entry.png; this program
// writes those exact bytes to /output/entry.png. It touches no network, so
// every run produces the same file.
//
// Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const repoRoot = fileURLToPath(new URL('.', import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const source = join(repoRoot, 'entry.png');
const target = join(outDir, 'entry.png');

const picture = readFileSync(source);
const size = readPngSize(picture);
if (size === null) {
  // Not a picture the gate can read: refuse to write anything.
  console.error('entry.png is not a PNG file');
  process.exit(1);
}
if (picture.length > 1048576) {
  console.error(`entry.png is ${picture.length} bytes, over the 1 MiB cap`);
}
if (size.width > 1024 || size.height > 1024) {
  console.error(
    `entry.png is ${size.width}x${size.height}, over the 1024x1024 cap`,
  );
}

mkdirSync(outDir, { recursive: true });
writeFileSync(target, picture);

/** Width and height from the IHDR chunk of a PNG buffer, else null. */
function readPngSize(bytes: Buffer): { width: number; height: number } | null {
  const magic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (bytes.length < 24) return null;
  for (let i = 0; i < magic.length; i++) {
    if (bytes[i] !== magic[i]) return null;
  }
  if (bytes.toString('ascii', 12, 16) !== 'IHDR') return null;
  return { width: bytes.readUInt32BE(16), height: bytes.readUInt32BE(20) };
}
