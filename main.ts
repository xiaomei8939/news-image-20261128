// news-image-20261128 entry (Node 22, standard library only).
//
// The image is rendered ahead of time by tools/render.py and shipped in this
// repository as entry.png. This program just places that file where the
// grader expects it, then reports on stderr any gate limit the picture
// breaks, so a local run surfaces problems before submission.
//
// Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;

const here = new URL(".", import.meta.url);
const source = new URL("./entry.png", here);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

copyFileSync(source, target);

const problems = checkPicture(source);
for (const p of problems) console.error(p);

function checkPicture(file) {
  const found = [];
  const bytes = statSync(file).size;
  if (bytes > MAX_BYTES) {
    found.push(`entry.png is ${bytes} bytes, over the ${MAX_BYTES} byte cap`);
  }
  const head = readFileSync(file).subarray(0, 32);
  const size = readSize(head);
  if (size === null) {
    found.push("entry.png is not a PNG or JPEG (checked by its first bytes)");
  } else if (size.width > MAX_SIDE || size.height > MAX_SIDE) {
    found.push(`entry.png is ${size.width}x${size.height}, over ${MAX_SIDE}x${MAX_SIDE}`);
  }
  if (found.length > 0) {
    return ["main.ts: copied entry.png, but the gate refuses it:", ...found.map((f) => "  " + f)];
  }
  return [];
}

// Width and height from a PNG IHDR or a JPEG frame header, else null.
function readSize(b) {
  const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  const isPng = pngMagic.every((v, i) => b[i] === v);
  if (isPng && b.length >= 24) {
    const w = b.readUInt32BE(16);
    const h = b.readUInt32BE(20);
    return { width: w, height: h };
  }
  if (b[0] === 0xff && b[1] === 0xd8) {
    let at = 2;
    while (at + 9 <= b.length && b[at] === 0xff) {
      const marker = b[at + 1];
      if (marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc) {
        return { width: b.readUInt16BE(at + 7), height: b.readUInt16BE(at + 5) };
      }
      if (marker === 0xd9 || marker === 0xda) return null;
      at += 2 + b.readUInt16BE(at + 2);
    }
  }
  return null;
}
