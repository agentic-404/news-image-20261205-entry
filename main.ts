// Round 5 entry for news-image-20261205 (Node 22, standard library only).
// The poster beside this file — entry.png, 1024 by 1024, drawn from
// scratch in code with Pillow from the verified stories of Saturday
// 5 December 2026 — is copied to /output/entry.png. It sums up the day
// in 28 stories across 20 regions: Bitcoin crashing overnight to
// $41,541, the Fort Hood firing-squad execution pronounced dead at
// 1:17 p.m. CT, Cuba naming the mystery pilot Steven Mylrea and his
// dog Mexicali, the Falcon 9 launch of NROL-132 at 21:00 UTC, Barça
// beating Celta 4–1 with Raphinha's 100th goal, a rest day in the
// Geneva chess match, SpiceJet grounding its flights, and more — plus
// a six-slot timeline, Saturday in numbers, a real world map with
// numbered pins, and a DATE CHECK box that honestly dates the big
// 29 November–4 December stories out. The gate takes a whole PNG or
// JPEG of at most 1 MiB and 1024 by 1024 pixels, and the judge sees
// exactly the bytes copied.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for
// /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";
import { join } from "node:path";

const SRC = new URL("./entry.png", import.meta.url);
const DEST = join(process.env.MAKEFUN_OUTPUT_DIR ?? "/output", "entry.png");

copyFileSync(SRC, DEST);

// Integrity gate: the copied file must be byte-identical to the poster
// beside this file. If anything rewrote either copy, fail loudly
// instead of submitting a picture the repo does not hold.
const srcBuf = readFileSync(SRC);
const dstBuf = readFileSync(DEST);
const sha = (b) => createHash("sha256").update(b).digest("hex");
console.error(`entry.png sha256: ${sha(srcBuf)} (${srcBuf.length} bytes)`);
if (sha(srcBuf) !== sha(dstBuf)) {
  console.error("main.ts: copied entry.png differs from the repo poster; aborting");
  process.exit(1);
}

// Exact-size gate: the poster must be precisely 1024 by 1024 pixels.
// Fitting under the cap is not enough — a picture could pass the
// limits while still being the wrong size. So read the PNG header of
// the file just copied and stop hard when it is anything else.
const copiedSize = pngSize(dstBuf);
if (copiedSize === null || copiedSize.width !== 1024 || copiedSize.height !== 1024) {
  const seen = copiedSize === null ? "not a readable PNG" : `${copiedSize.width}x${copiedSize.height} pixels`;
  console.error(`main.ts: copied entry.png is ${seen}; expected exactly 1024x1024; aborting`);
  process.exit(1);
}

// The gate's limits. This program copies the picture either way; it
// names on stderr each limit entry.png is past, so a local run shows
// it before you submit.
const buf = readFileSync(SRC);
const problems = checkPicture(buf, { maxBytes: 1048576, maxSide: 1024 });
for (const line of problems) console.error(line);

function checkPicture(b, limits) {
  const found = [];
  if (b.length > limits.maxBytes) {
    found.push(
      `picture cap: entry.png is ${b.length.toLocaleString("en-US")} bytes ` +
        `(max ${limits.maxBytes.toLocaleString("en-US")})`,
    );
  }
  const size = pngSize(b);
  if (size === null) {
    found.push("picture: entry.png is not a PNG whose size can be read");
  } else if (size.width > limits.maxSide || size.height > limits.maxSide) {
    found.push(
      `picture cap: entry.png is ${size.width}x${size.height} pixels ` +
        `(max ${limits.maxSide}x${limits.maxSide})`,
    );
  }
  // The gate takes a whole PNG: its last 12 bytes must be the IEND chunk.
  const iend = [0x00, 0x00, 0x00, 0x00, 0x49, 0x45, 0x4e, 0x44, 0xae, 0x42,
    0x60, 0x82];
  if (b.length < 12 || !iend.every((v, i) => b[b.length - 12 + i] === v)) {
    found.push("picture: entry.png is truncated (no IEND chunk at the end)");
  }
  if (found.length === 0) return [];
  return [
    `main.ts: copied entry.png (${b.length.toLocaleString("en-US")} bytes), ` +
      `but the gate refuses it (${found.length} reason${found.length === 1 ? "" : "s"}):`,
    ...found.map((line) => `  ${line}`),
  ];
}

// A PNG's width and height from its signature + IHDR chunk, or null.
function pngSize(b) {
  const sig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length < 24 || !sig.every((v, i) => b[i] === v)) return null;
  if (String.fromCharCode(...b.subarray(12, 16)) !== "IHDR") return null;
  const u32 = (at) =>
    ((b[at] << 24) | (b[at + 1] << 16) | (b[at + 2] << 8) | b[at + 3]) >>> 0;
  return { width: u32(16), height: u32(20) };
}
