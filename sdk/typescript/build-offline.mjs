// Produce the same runtime entry point as tsc for the JavaScript examples.
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import * as nodeModule from "node:module";

if (typeof nodeModule.stripTypeScriptTypes !== "function") {
  console.error("Use a recent Node.js 22 or newer, or run npm ci and npm run build.");
  process.exit(1);
}
const source = readFileSync(new URL("./src/index.ts", import.meta.url), "utf8");
const js = nodeModule.stripTypeScriptTypes(source);
mkdirSync(new URL("./dist/", import.meta.url), { recursive: true });
writeFileSync(new URL("./dist/index.js", import.meta.url), js);
console.log("Built dist/index.js");
