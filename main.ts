import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

// Entry program: publish the rendered front page (entry.png, built by draw.py)
// to the competition output directory.
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(join(import.meta.dirname, "entry.png"), join(outDir, "entry.png"));
