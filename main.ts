// news-image-20261205 — round 4 entry.
// "The World in One Day — Saturday 5 December 2026": 32 verified stories
// across 20 regions, 14 of them drawn. The poster itself is pre-rendered
// (see build/render.py); this program only copies it to the output
// directory and checks it against the competition's hard limits.
// Node 22, standard library only, no network access at runtime.

import { copyFileSync, mkdirSync, readFileSync, statSync, writeFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1024 * 1024; // 1 MiB
const MAX_DIM = 1024;

// SHA-256 of entry.png as rendered (211728 bytes). If the poster is
// swapped or corrupted, the content hash below will no longer match
// and the program refuses to go any further.
const EXPECTED_SHA256 =
  "b687b8aaa38246d593fc950432f3b1e08fc4f6fbf3b5701a4880712b3b568b6b";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

const png = readFileSync(source);
if (png.length === 0 || png.length > MAX_BYTES) {
  throw new Error(`entry.png is ${png.length} bytes; limit is ${MAX_BYTES}`);
}

// Content integrity: the bytes must be exactly the poster we rendered.
// A file that happens to be the right size and a valid PNG could still
// be the wrong image, so compare the full SHA-256 before doing anything
// with it. Nothing is copied until this passes.
const actual = createHash("sha256").update(png).digest("hex");
if (actual !== EXPECTED_SHA256) {
  throw new Error(
    `entry.png content mismatch: sha256 is ${actual}, expected ${EXPECTED_SHA256}`,
  );
}

// PNG signature: 89 50 4E 47 0D 0A 1A 0A.
const signature = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!png.subarray(0, 8).equals(signature)) {
  throw new Error("entry.png is not a PNG file");
}

// IHDR chunk: width and height are big-endian uint32 at bytes 16 and 20.
const width = png.readUInt32BE(16);
const height = png.readUInt32BE(20);
if (width === 0 || height === 0 || width > MAX_DIM || height > MAX_DIM) {
  throw new Error(`entry.png is ${width}x${height}; limit is ${MAX_DIM}x${MAX_DIM}`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

// Confirm the copy landed byte-for-byte.
const written = readFileSync(target);
if (!written.equals(png)) {
  throw new Error("output entry.png does not match the source file");
}
const digest = createHash("sha256").update(written).digest("hex");
console.log(
  `wrote ${target}: ${written.length} bytes, ${width}x${height}, sha256=${digest}`,
);
