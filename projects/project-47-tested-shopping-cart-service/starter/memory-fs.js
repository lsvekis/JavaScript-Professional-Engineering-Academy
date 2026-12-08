// memory-fs.js · an in-memory stand-in for node:fs/promises (provided).
// The browser terminal and the tests use it; cli.js passes the real require("node:fs/promises") instead.
const memoryFs = (initial = {}) => {
  const files = new Map();
  const dirs = new Set([""]);
  const norm = (p) => String(p).split("/").filter((s) => s && s !== ".").join("/");
  const parent = (k) => (k.includes("/") ? k.slice(0, k.lastIndexOf("/")) : "");
  const addDirs = (k) => {
    for (let d = parent(k); d; d = parent(d)) dirs.add(d);
  };
  const fail = (code, op, p) => {
    const text = { ENOENT: "no such file or directory", EEXIST: "file already exists", ENOTDIR: "not a directory" }[code];
    return Object.assign(new Error(code + ": " + text + ", " + op + " '" + p + "'"), { code });
  };
  for (const [p, text] of Object.entries(initial)) {
    const k = norm(p);
    if (p.endsWith("/")) dirs.add(k);
    else files.set(k, String(text));
    addDirs(k);
  }
  const later = async (fn) => fn();
  return {
    readFile: (p) => later(() => {
      if (!files.has(norm(p))) throw fail("ENOENT", "open", p);
      return files.get(norm(p));
    }),
    writeFile: (p, data) => later(() => {
      if (!dirs.has(parent(norm(p)))) throw fail("ENOENT", "open", p);
      files.set(norm(p), String(data));
    }),
    readdir: (p, opts = {}) => later(() => {
      const k = norm(p);
      if (!dirs.has(k)) throw fail(files.has(k) ? "ENOTDIR" : "ENOENT", "scandir", p);
      const pre = k ? k + "/" : "";
      const kids = new Map();
      for (const f of files.keys()) if (f.startsWith(pre) && !f.slice(pre.length).includes("/")) kids.set(f.slice(pre.length), "file");
      for (const d of dirs) if (d && d.startsWith(pre) && !d.slice(pre.length).includes("/")) kids.set(d.slice(pre.length), "dir");
      const names = [...kids.keys()].sort();
      return opts.withFileTypes ? names.map((name) => ({ name, isFile: () => kids.get(name) === "file", isDirectory: () => kids.get(name) === "dir" })) : names;
    }),
    mkdir: (p, opts = {}) => later(() => {
      const k = norm(p);
      if (dirs.has(k)) {
        if (opts.recursive) return;
        throw fail("EEXIST", "mkdir", p);
      }
      if (!dirs.has(parent(k)) && !opts.recursive) throw fail("ENOENT", "mkdir", p);
      dirs.add(k);
      addDirs(k);
    }),
    rename: (a, b) => later(() => {
      if (!files.has(norm(a))) throw fail("ENOENT", "rename", a);
      if (!dirs.has(parent(norm(b)))) throw fail("ENOENT", "rename", b);
      files.set(norm(b), files.get(norm(a)));
      files.delete(norm(a));
    }),
    unlink: (p) => later(() => {
      if (!files.delete(norm(p))) throw fail("ENOENT", "unlink", p);
    }),
    stat: (p) => later(() => {
      const k = norm(p);
      if (files.has(k)) return { size: files.get(k).length, isFile: () => true, isDirectory: () => false };
      if (dirs.has(k)) return { size: 0, isFile: () => false, isDirectory: () => true };
      throw fail("ENOENT", "stat", p);
    }),
    // Not part of node:fs: every file and its text, for the terminal's file panel and for tests.
    snapshot: () => Object.fromEntries([...files].sort(([a], [b]) => a.localeCompare(b))),
  };
};

if (typeof module !== "undefined" && module.exports) {
  module.exports = { memoryFs };
}
