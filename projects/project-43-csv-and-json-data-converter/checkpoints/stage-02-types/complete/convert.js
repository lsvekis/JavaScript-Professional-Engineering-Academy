// convert.js · CSV and JSON conversion. A real CSV parser (quotes, commas and line breaks inside fields), type inference and a command line.

// Parses CSV text into { headers, records } where each record is an object of strings.
function parseCsv(text) {
  const rows = [];
  let row = [];
  let field = "";
  let quoted = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (quoted) {
      if (c === '"' && text[i + 1] === '"') {
        field += '"';
        i++;
      } else if (c === '"') quoted = false;
      else field += c;
    } else if (c === '"') quoted = true;
    else if (c === ",") {
      row.push(field);
      field = "";
    } else if (c === "\n" || c === "\r") {
      if (c === "\r" && text[i + 1] === "\n") i++;
      row.push(field);
      rows.push(row);
      row = [];
      field = "";
    } else field += c;
  }
  if (field !== "" || row.length) {
    row.push(field);
    rows.push(row);
  }
  const [headers = [], ...body] = rows.filter((r) => !(r.length === 1 && r[0] === ""));
  const records = body.map((r, i) => {
    if (r.length !== headers.length) throw new Error("Row " + (i + 2) + " has " + r.length + " values but the header has " + headers.length + ".");
    return Object.fromEntries(headers.map((h, j) => [h, r[j]]));
  });
  return { headers, records };
}

// Writes records (objects) as CSV text.
function toCsv(records) {
  const headers = [...new Set(records.flatMap((r) => Object.keys(r)))];
  const cell = (v) => {
    const s = v === null || v === undefined ? "" : String(v);
    return /[",\n\r]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s;
  };
  return [headers, ...records.map((r) => headers.map((h) => r[h]))].map((row) => row.map(cell).join(",")).join("\n") + "\n";
}

// Turns one CSV string into the value it most likely means.
function inferValue(text) {
  if (text === "") return null;
  if (text === "true" || text === "false") return text === "true";
  if (/^-?(0|[1-9]\d*)(\.\d+)?$/.test(text)) return Number(text);
  return text;
}

// Records with typed values.
function typeRecords(records) {
  return records.map((r) => Object.fromEntries(Object.entries(r).map(([k, v]) => [k, inferValue(v)])));
}

// The type of each column after inference.
function columnTypes(headers, typed) {
  const out = {};
  for (const h of headers) {
    const kinds = new Set(typed.map((r) => r[h]).filter((v) => v !== null).map((v) => (typeof v === "string" ? "text" : typeof v)));
    out[h] = kinds.size === 0 ? "empty" : kinds.size > 1 ? "mixed" : [...kinds][0];
  }
  return out;
}

// Runs one command. Used by cli.js (real disk) and the tests (memory-fs).
async function runCli(args, { fs }) {
  // TODO (stage 3): convert <in> <out> [--pretty]: csv→json (typed, pretty with 2 spaces when --pretty) or json→csv (must be an array of objects); preview <csv>; help; ENOENT → 'File not found: <name>'; parse errors → '<file>: <message>'; all failures exit 1
  return { output: ["runCli is not written yet."], code: 1 };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { parseCsv, toCsv, inferValue, typeRecords, columnTypes, runCli };
}
