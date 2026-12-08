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
  // TODO (stage 3): count moves by their target folder name, sorted by name: 'documents: 2, images: 1'
  return "";
}

// Runs one command. Used by cli.js (real disk) and the tests (memory-fs).
async function runCli(args, { fs }) {
  // TODO (stage 3): commands plan [dir], apply [dir], undo, help (default dir 'inbox'); ENOENT on scan → 'Folder not found: <dir>' code 1; apply writes LOG_FILE; undo renames back in reverse order and unlinks the log
  return { output: ["runCli is not written yet."], code: 1 };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { CATEGORIES, LOG_FILE, dirOf, categoryFor, planMoves, scan, applyMoves, summarize, runCli };
}
