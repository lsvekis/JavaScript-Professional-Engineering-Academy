// convert.js · CSV and JSON conversion. A real CSV parser (quotes, commas and line breaks inside fields), type inference and a command line.

// Parses CSV text into { headers, records } where each record is an object of strings.
function parseCsv(text) {
  // TODO (stage 1): walk the text one character at a time with a quoted flag; "" inside quotes is a quote; commas end fields and line breaks (\n, \r\n) end rows outside quotes; drop blank lines; the first row is the header; a row of a different length throws
  return { headers: [], records: [] };
}

// Writes records (objects) as CSV text.
function toCsv(records) {
  // TODO (stage 1): headers = every key in order of first appearance; quote a field (doubling quotes) when it has a comma, quote or line break; null/undefined → empty; lines joined with \n plus a final \n
  return "";
}

// Turns one CSV string into the value it most likely means.
function inferValue(text) {
  // TODO (stage 2): '' → null; 'true'/'false' → booleans; /^-?(0|[1-9]\d*)(\.\d+)?$/ → Number; otherwise the text unchanged
  return text;
}

// Records with typed values.
function typeRecords(records) {
  // TODO (stage 2): map every record to a copy with inferValue applied to each field
  return records;
}

// The type of each column after inference.
function columnTypes(headers, typed) {
  // TODO (stage 2): for each header: the set of typeof values (null ignored) → 'number', 'boolean', 'text' for string, 'empty' when none, 'mixed' when more than one
  return {};
}

// Runs one command. Used by cli.js (real disk) and the tests (memory-fs).
async function runCli(args, { fs }) {
  // TODO (stage 3): convert <in> <out> [--pretty]: csv→json (typed, pretty with 2 spaces when --pretty) or json→csv (must be an array of objects); preview <csv>; help; ENOENT → 'File not found: <name>'; parse errors → '<file>: <message>'; all failures exit 1
  return { output: ["runCli is not written yet."], code: 1 };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { parseCsv, toCsv, inferValue, typeRecords, columnTypes, runCli };
}
