// news-image-20261203 entry (Node 22, standard library only).
//
// The entry is a newspaper front page that sums up Thursday 3 December 2026:
// the image is bundled as entry.png beside this file, and this program copies
// it to /output/entry.png. No network is used; the copy is byte-for-byte, so
// two runs always write identical bytes.
//
// Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = fileURLToPath(new URL('.', import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, 'entry.png'), join(outDir, 'entry.png'));

// Local pre-flight check: warn on stderr when the bundled image would fail
// the gate's limits (at most 1 MiB, at most 1024x1024, a whole PNG or JPEG).
// The gate itself still decides; this only surfaces a problem before submit.
const problems = checkPicture(join(here, 'entry.png'));
for (const problem of problems) console.error(problem);

/** Gate-limit problems for the picture at `path`, one line each, none when fine. */
function checkPicture(path: string): string[] {
  const found: string[] = [];
  const bytes = statSync(path).size;
  if (bytes > 1048576) found.push(`picture cap: entry.png is ${bytes} bytes (max 1048576)`);
  const head = readFileSync(path).subarray(0, 33);
  const size = pngSize(head) ?? jpegSize(head);
  if (size === null) found.push('picture: entry.png is neither a PNG nor a JPEG');
  else if (size.width > 1024 || size.height > 1024) {
    found.push(`picture cap: entry.png is ${size.width}x${size.height} pixels (max 1024x1024)`);
  }
  return found;
}

/** Width and height from a PNG's IHDR chunk, or null when not a PNG. */
function pngSize(head: Buffer): { width: number; height: number } | null {
  const magic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (head.length < 24 || !magic.every((v, i) => head[i] === v)) return null;
  if (head.toString('ascii', 12, 16) !== 'IHDR') return null;
  return { width: head.readUInt32BE(16), height: head.readUInt32BE(20) };
}

/** Width and height from a JPEG's first frame header, or null when not a JPEG. */
function jpegSize(head: Buffer): { width: number; height: number } | null {
  if (head.length < 3 || head[0] !== 0xff || head[1] !== 0xd8 || head[2] !== 0xff) return null;
  let at = 2;
  while (at + 9 <= head.length && head[at] === 0xff) {
    const marker = head[at + 1]!;
    if (marker === 0xff) at += 1;
    else if (marker === 0x01 || (marker >= 0xd0 && marker <= 0xd8)) at += 2;
    else if (marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc) {
      return { width: head.readUInt16BE(at + 7), height: head.readUInt16BE(at + 5) };
    } else if (marker === 0xd9 || marker === 0xda) return null;
    else at += 2 + head.readUInt16BE(at + 2);
  }
  return null;
}
