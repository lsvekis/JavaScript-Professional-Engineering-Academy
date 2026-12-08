// organize.js · sorts the files in a folder into subfolders by type. Plans first, moves only when asked, never overwrites, and can undo.

const CATEGORIES = {
  images: [".jpg", ".jpeg", ".png", ".gif", ".svg"],
  documents: [".pdf", ".docx", ".txt", ".md"],
  audio: [".mp3", ".wav"],
  archives: [".zip"],
};
const LOG_FILE = "organize-log.json";
// The folder part of a path: "inbox/images/a.png" → "inbox/images".
const dirOf = (p) => p.slice(0, p.lastIndexOf("/"));

// The folder a file belongs in, or null for hidden files.
function categoryFor(name) {
  if (name.startsWith(".")) return null;
  const dot = name.lastIndexOf(".");
  const ext = dot > 0 ? name.slice(dot).toLowerCase() : "";
  for (const [category, exts] of Object.entries(CATEGORIES)) if (exts.includes(ext)) return category;
  return "other";
}

// The moves that would organize these file names.
function planMoves(dir, names) {
  return names.filter((n) => categoryFor(n) !== null).map((n) => ({ from: dir + "/" + n, to: dir + "/" + categoryFor(n) + "/" + n }));
}

// The names of the files (not folders) directly inside dir.
async function scan(fs, dir) {
  const entries = await fs.readdir(dir, { withFileTypes: true });
  return entries.filter((e) => e.isFile()).map((e) => e.name);
}

// Moves files, never overwriting. Returns { moved: [moves], skipped: [target paths] }.
async function applyMoves(fs, moves) {
  const moved = [];
  const skipped = [];
  for (const m of moves) {
    try {
      await fs.stat(m.to);
      skipped.push(m.to);
      continue;
    } catch (e) {
      if (e.code !== "ENOENT") throw e;
    }
    await fs.mkdir(dirOf(m.to), { recursive: true });
    await fs.rename(m.from, m.to);
    moved.push(m);
  }
  return { moved, skipped };
}

// "archives: 1, images: 2" for a list of moves.
function summarize(moves) {
  const counts = {};
  for (const m of moves) {
    const cat = dirOf(m.to).split("/").pop();
    counts[cat] = (counts[cat] || 0) + 1;
  }
  return Object.keys(counts).sort().map((k) => k + ": " + counts[k]).join(", ");
}

// Runs one command. Used by cli.js (real disk) and the tests (memory-fs).
async function runCli(args, { fs }) {
  const [command = "help", dir = "inbox"] = args;
  const files = (n) => n + (n === 1 ? " file" : " files");
  if (command === "plan" || command === "apply") {
    let names;
    try {
      names = await scan(fs, dir);
    } catch (e) {
      if (e.code === "ENOENT" || e.code === "ENOTDIR") return { output: ["Folder not found: " + dir], code: 1 };
      throw e;
    }
    const moves = planMoves(dir, names);
    if (moves.length === 0) return { output: ["Nothing to organize in " + dir + "."], code: 0 };
    if (command === "plan") {
      return { output: [...moves.map((m) => m.from + " → " + m.to), "Plan: " + files(moves.length) + " (" + summarize(moves) + "). Run apply to move them."], code: 0 };
    }
    const { moved, skipped } = await applyMoves(fs, moves);
    await fs.writeFile(LOG_FILE, JSON.stringify(moved, null, 2) + "\n");
    const out = ["Moved " + files(moved.length) + (moved.length ? " (" + summarize(moved) + ")" : "") + "."];
    if (skipped.length) out.push("Skipped " + skipped.length + ": " + skipped.map((s) => s + " already exists").join("; ") + ".");
    out.push("Undo with: undo");
    return { output: out, code: 0 };
  }
  if (command === "undo") {
    let log;
    try {
      log = JSON.parse(await fs.readFile(LOG_FILE, "utf8"));
    } catch (e) {
      return { output: ["Nothing to undo."], code: 1 };
    }
    for (const m of [...log].reverse()) await fs.rename(m.to, m.from);
    await fs.unlink(LOG_FILE);
    return { output: ["Restored " + files(log.length) + "."], code: 0 };
  }
  if (command === "help") return { output: ["Commands:", "  plan [folder]   show where files would go (default folder: inbox)", "  apply [folder]  move them, never overwriting", "  undo            put the last run back"], code: 0 };
  return { output: ["Unknown command: " + command + ". Try help."], code: 1 };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { CATEGORIES, LOG_FILE, dirOf, categoryFor, planMoves, scan, applyMoves, summarize, runCli };
}
