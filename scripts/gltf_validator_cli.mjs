#!/usr/bin/env node
// Thin local CLI around the Khronos glTF Validator package installed in .toolchain.
// Usage: node scripts/gltf_validator_cli.mjs --module <module.mjs> --input <file.glb> --out <report.json>
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";

function arg(name) {
  const i = process.argv.indexOf(name);
  return i >= 0 ? process.argv[i + 1] : null;
}

const modulePath = arg("--module");
const input = arg("--input");
const out = arg("--out");
if (!modulePath || !input) {
  console.error("missing --module or --input");
  process.exit(2);
}
const validator = await import(pathToFileURL(path.resolve(modulePath)).href);
const bytes = new Uint8Array(fs.readFileSync(input));
try {
  const report = await validator.validateBytes(bytes, {
    uri: path.basename(input),
    format: input.toLowerCase().endsWith(".glb") ? "glb" : "gltf",
    writeTimestamp: false,
    maxIssues: 50,
  });
  const summary = {
    ok: report.issues.numErrors === 0,
    validatorVersion: report.validatorVersion,
    input: path.basename(input),
    inputBytes: bytes.length,
    issues: report.issues,
    info: report.info,
  };
  if (out) {
    fs.mkdirSync(path.dirname(out), { recursive: true });
    fs.writeFileSync(out, JSON.stringify(summary, null, 2) + "\n");
  }
  console.log(JSON.stringify({
    ok: summary.ok,
    numErrors: report.issues.numErrors,
    numWarnings: report.issues.numWarnings,
    totalTriangleCount: report.info?.totalTriangleCount,
    animationCount: report.info?.animationCount,
    hasSkins: report.info?.hasSkins,
  }));
  process.exit(summary.ok ? 0 : 1);
} catch (error) {
  const summary = {
    ok: false,
    validatorVersion: validator.version ? validator.version() : "unknown",
    input: path.basename(input),
    inputBytes: bytes.length,
    rejected: true,
    error: String(error),
  };
  if (out) {
    fs.mkdirSync(path.dirname(out), { recursive: true });
    fs.writeFileSync(out, JSON.stringify(summary, null, 2) + "\n");
  }
  console.log(JSON.stringify(summary));
  process.exit(1);
}
