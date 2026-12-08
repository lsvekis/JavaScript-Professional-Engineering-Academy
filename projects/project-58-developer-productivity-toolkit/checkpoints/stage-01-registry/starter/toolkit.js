// toolkit.js · a plugin-style toolkit: a tool registry, five tools (case converter, Base64, JSON formatter, regex tester, line diff), pipelines that chain tools and share codes that reopen a tool with its input.

// A registry of tools. Each tool: { id, name, description, mainOption, options, run(input, options) → { output, info } }.
function createRegistry() {
  // TODO (stage 1): register(tool) checks the id (/^[a-z][a-z0-9-]*$/: "A tool needs an id like 'json' or 'line-diff'."), duplicates ('A tool called "x" is already registered.') and run ('Tool "x" needs a run function.'); list() gives { id, name, description }; run(id, input, options) returns { ok: true, output, info } or { ok: false, error } and never throws
  return { register() {}, list: () => [], get: () => undefined, run: () => ({ ok: false, error: 'Not built yet.' }) };
}

// Words in an identifier or a sentence.
function splitWords(text) {
  // TODO (stage 1): split before capitals (also HTTPResponse → HTTP Response), then on anything that is not a letter or digit; lower-case every word
  return [];
}

// Converts text to an identifier style.
function convertCase(text, style) {
  // TODO (stage 1): styles camel, pascal, snake, kebab, constant, title; unknown → Error('Unknown style "x".')
  return "";
}

// UTF-8 text to Base64.
function toBase64(text) {
  // TODO (stage 1): TextEncoder bytes → binary string → btoa
  return "";
}

// Base64 back to UTF-8 text.
function fromBase64(code) {
  // TODO (stage 1): remove whitespace; check /^[A-Za-z0-9+/]*={0,2}$/ and length % 4 ('Not valid Base64.'); atob → bytes → TextDecoder with fatal: true ('The decoded bytes are not UTF-8 text.')
  return "";
}

// Formats JSON. Returns { output, info }.
function formatJson(text, mode = "format") {
  // TODO (stage 2): parse ('Invalid JSON: check quotes, commas and brackets.'); mode format (2 spaces), minify, or sort (keys sorted at every level, 2 spaces); info 'Object with n keys', 'Array with n items' or the type
  return { output: '', info: '' };
}

// Every match of a pattern.
function findMatches(text, pattern, flags = "") {
  // TODO (stage 2): empty pattern → 'Enter a pattern.'; build the RegExp with g added, invalid → 'Invalid regular expression.'; up to 100 { match, index, groups } from matchAll
  return [];
}

// A line-by-line diff.
function lineDiff(a, b) {
  // TODO (stage 2): longest-common-subsequence table over the lines; walk it to emit { type: ' ' | '-' | '+', text }, removed lines before added ones
  return [];
}

// Reads "case:kebab > base64:encode".
function parsePipeline(text) {
  // TODO (stage 3): split on '>', trim; each step 'tool:option' or 'tool' → { tool, option }; no steps → Error('Add at least one step like case:snake.')
  return [];
}

// Runs tools one after another.
function runPipeline(registry, text, input) {
  // TODO (stage 3): run each step with registry.run(tool, current, { [mainOption]: option }); record { tool, ok, output | error }; stop at the first failure; return { ok, output, steps }
  return { ok: false, output: input, steps: [] };
}

// A share code for one run.
function encodeShare(tool, input, options) {
  // TODO (stage 3): toBase64(JSON.stringify({ t: tool, i: input, o: options }))
  return "";
}

// Reads a share code. Returns { tool, input, options }.
function decodeShare(code, registry) {
  // TODO (stage 3): fromBase64 + JSON.parse; must have a known tool, a string input and an options object; anything else → Error('This share code is not valid.')
  return null;
}

// The toolkit's tools. Adding a tool means adding one register call.
const registry = createRegistry();
registry.register({ id: "case", name: "Case converter", description: "camelCase, PascalCase, snake_case, kebab-case, CONSTANT_CASE and Title Case.", mainOption: "style",
  options: [{ name: "style", label: "Style", choices: ["camel", "pascal", "snake", "kebab", "constant", "title"] }],
  run: (input, o) => ({ output: convertCase(input, o.style || "camel"), info: splitWords(input).length + " words" }) });
registry.register({ id: "base64", name: "Base64", description: "Encode or decode UTF-8 text.", mainOption: "mode",
  options: [{ name: "mode", label: "Mode", choices: ["encode", "decode"] }],
  run: (input, o) => (o.mode === "decode" ? { output: fromBase64(input), info: "Decoded" } : { output: toBase64(input), info: new TextEncoder().encode(input).length + " bytes encoded" }) });
registry.register({ id: "json", name: "JSON formatter", description: "Format, minify or sort JSON.", mainOption: "mode",
  options: [{ name: "mode", label: "Mode", choices: ["format", "minify", "sort"] }],
  run: (input, o) => formatJson(input, o.mode || "format") });
registry.register({ id: "regex", name: "Regex tester", description: "List every match with its position and groups.", mainOption: "pattern",
  options: [{ name: "pattern", label: "Pattern" }, { name: "flags", label: "Flags" }],
  run: (input, o) => {
    const m = findMatches(input, o.pattern || "", o.flags || "");
    return { output: m.map((x) => x.index + ": " + x.match + (x.groups.length ? " [" + x.groups.join(", ") + "]" : "")).join("\n"), info: m.length + (m.length === 1 ? " match" : " matches") };
  } });
registry.register({ id: "diff", name: "Line diff", description: "Compare the input with another text line by line.", mainOption: "compareWith",
  options: [{ name: "compareWith", label: "Compare with", multiline: true }],
  run: (input, o) => {
    const d = lineDiff(input, o.compareWith || "");
    return { output: d.map((l) => l.type + " " + l.text).join("\n"), info: "+" + d.filter((l) => l.type === "+").length + " −" + d.filter((l) => l.type === "-").length };
  } });

if (typeof module !== "undefined" && module.exports) {
  module.exports = { registry, createRegistry, splitWords, convertCase, toBase64, fromBase64, formatJson, findMatches, lineDiff, parsePipeline, runPipeline, encodeShare, decodeShare };
}
