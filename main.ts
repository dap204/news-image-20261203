import { chmodSync, copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

// Entry program: publish the rendered front page (entry.png, built by draw.py)
// to the competition output directory.
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
const outFile = join(outDir, "entry.png");
copyFileSync(join(import.meta.dirname, "entry.png"), outFile);
chmodSync(outFile, 0o644);
