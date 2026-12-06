// news-image-20261206-r2: the graded program copies the pre-rendered entry.png
// (drawn at build time by render.py, a PIL script that runs on the builder's
// machine only) to the output directory. Node 22, standard library only: the
// grading container installs nothing and has no network, so the image ships in
// the repository and this program only copies bytes.
//
// The image is resolved relative to this file, never via the working directory:
// the grader runs with cwd "/" and the repository mounted read-only at /bot.
// The copy is byte-for-byte deterministic: two runs write identical bytes.
//
// Local check: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
