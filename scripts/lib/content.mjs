// Reads the canonical content (manifest + curriculum + debugging + projects) from the repository.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
export const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
export const readJSON = (p) => JSON.parse(fs.readFileSync(path.join(ROOT, p), "utf8"));
export const readText = (p) => fs.readFileSync(path.join(ROOT, p), "utf8");
export const exists = (p) => fs.existsSync(path.join(ROOT, p));

export function loadAll() {
  const man = readJSON("manifest/curriculum.json");
  const lessons = [];
  for (const L of man.lessons) {
    if (!exists(L.path + "/lesson.json")) continue;
    const data = readJSON(L.path + "/lesson.json");
    data.path = L.path;
    data.examples = data.examples.map((e) => ({ ...e, code: readText(L.path + "/" + e.files.js), html: e.files.html ? readText(L.path + "/" + e.files.html) : "", css: e.files.css ? readText(L.path + "/" + e.files.css) : "" }));
    data.exerciseData = data.exercises.map((xid) => {
      const dir = fs.readdirSync(path.join(ROOT, L.path, "exercises")).find((d) => d.startsWith(xid + "-") || d === xid);
      if (!dir) return { id: xid, missing: true };
      const base = L.path + "/exercises/" + dir;
      const x = readJSON(base + "/exercise.json");
      return { ...x, dir: base, starter: readText(base + "/starter/main.js"), solution: readText(base + "/solution/main.js"), tests: readJSON(base + "/tests/tests.json").tests };
    });
    lessons.push(data);
  }
  const debugging = [];
  if (exists("debugging")) for (const dir of fs.readdirSync(path.join(ROOT, "debugging")).sort()) {
    const base = "debugging/" + dir;
    if (!exists(base + "/investigation.json")) continue;
    const d = readJSON(base + "/investigation.json");
    debugging.push({ ...d, dir: base, broken: readText(base + "/broken/main.js"), fixed: readText(base + "/fixed/main.js"), tests: readJSON(base + "/tests/tests.json").tests });
  }
  const projects = [];
  for (const P of man.projects) {
    if (!exists(P.path + "/project.json")) continue;
    const p = readJSON(P.path + "/project.json"); p.path = P.path; projects.push(p);
  }
  return { man, lessons, debugging, projects };
}
