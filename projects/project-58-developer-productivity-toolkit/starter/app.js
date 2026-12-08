// app.js · builds the tool picker and each tool's options from the registry, shows output, history, pipelines and share codes. You write this file.

const $ = (id) => document.querySelector("#" + id);
let current = "case";
let history = [];

// The tool picker, built from the registry.
function renderPicker() {
  // TODO (stage 1): fill #tool with registry.list() (value = id, text = name)
}

// Controls generated from the tool's option descriptions.
function renderOptions() {
  // TODO (stage 1): #tool-desc gets the description; #options gets a labelled control per option: a select for choices, a textarea when multiline, otherwise an input; ids 'opt-<name>', data-option = name
}

// Reads the current option values.
function readOptions() {
  // TODO (stage 1): an object { name: value } from every [data-option] control
  return {};
}

// Runs the current tool.
function runCurrent() {
  // TODO (stage 1): registry.run(current, input, readOptions()); show output and info, or the error (and clear the output); then addHistory for successful runs
}

// Tool, option and input events.
function bindTool() {
  // TODO (stage 1): #tool change → current, renderOptions, runCurrent; #run click; input/change inside #options and input on #input → runCurrent
}

// Remembers recent runs.
function addHistory(entry) {
  // TODO (stage 2): put the run first in history unless it equals the latest one; keep 5; renderHistory
}

// The history list.
function renderHistory() {
  // TODO (stage 2): a button per entry '<tool>: <first 30 characters of input>' (data-history = index)
}

// Reopens a run (from history or a share code).
function restore(entry) {
  // TODO (stage 2): set current, the picker, the input and every option control from a { tool, input, options } entry; then runCurrent
}

// History clicks.
function bindHistory() {
  // TODO (stage 2): clicks on history buttons restore that entry
}

// Pipelines.
function bindPipeline() {
  // TODO (stage 3): Run pipeline: runPipeline(registry, #pipeline, #input) in try/catch; a li per step '1. case: parse-http-response' or '2. base64 failed: …'; the final output goes to #output
}

// Share codes.
function bindShare() {
  // TODO (stage 3): Create share code → encodeShare into #share-code; Open → decodeShare(#load-code) then restore, with 'Opened <tool name>.' or the error in #share-status
}

renderPicker();
renderOptions();
bindTool();
bindHistory();
bindPipeline();
bindShare();
runCurrent();
