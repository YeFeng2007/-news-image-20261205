// main.ts — news-image-20261205 entry (Node 22, standard library only).
// The entry image lives beside this file as entry.png; the program copies it
// to the output directory (MAKEFUN_OUTPUT_DIR, or /output in the grader).
// With MAKEFUN_VERIFY=1 it reads the copy back, prints its SHA-256, and
// exits non-zero when EXPECT_SHA256 is set and does not match.
// Run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { join } from "node:path";

const src = new URL("./entry.png", import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const out = join(outDir, "entry.png");
copyFileSync(src, out);

if (process.env.MAKEFUN_VERIFY === "1") {
  const back = readFileSync(out);
  const hex = createHash("sha256").update(back).digest("hex");
  console.log(`verified ${hex}`);
  const expect = process.env.EXPECT_SHA256 ?? "";
  if (expect && hex !== expect) {
    console.error(`sha256 mismatch: expected ${expect}`);
    process.exit(1);
  }
} else {
  console.log(`wrote ${out}`);
}
