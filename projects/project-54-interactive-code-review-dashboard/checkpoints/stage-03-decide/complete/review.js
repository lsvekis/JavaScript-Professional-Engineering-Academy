// review.js · a small code reviewer: a unified-diff parser, review rules made by a factory, findings sorted by severity, a risk score, dismissals that need a reason and a review decision written as Markdown.

// A fictional pull request as a unified diff. The "key" in it is not a real secret.
const DIFF = "diff --git a/src/cart.js b/src/cart.js\n--- a/src/cart.js\n+++ b/src/cart.js\n@@ -10,3 +10,10 @@ function total(items) {\n   const subtotal = items.reduce((s, i) => s + i.price * i.qty, 0);\n-  return subtotal;\n+  console.log(\"subtotal\", subtotal);\n+  return applyDiscount(subtotal, currentCode);\n }\n+\n+function applyDiscount(amount, code) {\n+  if (code == \"SAVE10\") return amount * 0.9;\n+  // TODO: support more codes\n+  return amount;\n+}\ndiff --git a/src/api.js b/src/api.js\n--- a/src/api.js\n+++ b/src/api.js\n@@ -1,4 +1,6 @@\n const BASE = \"https://api.example.com\";\n+const API_KEY = \"demo-123-not-real\";\n+\n export async function getCodes() {\n-  return fetch(BASE + \"/codes\");\n+  return fetch(BASE + \"/codes\", { headers: { \"x-key\": API_KEY } });\n }\ndiff --git a/src/view.js b/src/view.js\n--- a/src/view.js\n+++ b/src/view.js\n@@ -20,2 +20,4 @@ export function showTotal(el, total) {\n-  el.textContent = total.toFixed(2);\n+  el.innerHTML = \"<b>\" + total.toFixed(2) + \"</b>\";\n+  const note = document.querySelector(\"#note\");\n+  note.innerHTML = params.get(\"msg\");\n }\n";
const SEVERITY_ORDER = { error: 0, warning: 1, info: 2 };
const POINTS = { error: 10, warning: 3, info: 1 };

// Parses a unified diff into [{ file, added: [{ line, text }], removed }].
function parseDiff(text) {
  const files = [];
  let current = null;
  let line = 0;
  for (const raw of text.split("\n")) {
    if (raw.startsWith("+++ ")) {
      current = { file: raw.slice(4).replace(/^b\//, ""), added: [], removed: 0 };
      files.push(current);
    } else if (raw.startsWith("@@")) {
      line = Number(/\+(\d+)/.exec(raw)[1]);
    } else if (!current || raw.startsWith("--- ") || raw.startsWith("diff ")) {
      continue;
    } else if (raw.startsWith("+")) {
      current.added.push({ line: line++, text: raw.slice(1) });
    } else if (raw.startsWith("-")) {
      current.removed += 1;
    } else if (raw.startsWith(" ")) {
      line += 1;
    }
  }
  return files;
}

// Totals for the whole diff.
function diffStats(files) {
  return { files: files.length, added: files.reduce((s, f) => s + f.added.length, 0), removed: files.reduce((s, f) => s + f.removed, 0) };
}

// Factory for review rules.
function createRule(id, severity, pattern, message) {
  return { id, severity, message, check: (text) => pattern.test(text) };
}

const RULES = [
  createRule("console-log", "warning", /console\.log\(/, "Remove debugging output."),
  createRule("loose-equality", "warning", /[^=!<>]==[^=]/, "Use === instead of ==."),
  createRule("todo", "info", /\bTODO\b/, "Unfinished work marked TODO."),
  createRule("secret", "error", /(api[_-]?key|secret|password|token)\s*[:=]\s*["'][^"']+["']/i, "Possible secret in code."),
  createRule("inner-html", "error", /\.innerHTML\s*=/, "innerHTML with data can allow XSS; use textContent."),
  createRule("eval", "error", /\beval\(/, "Never eval text."),
];

// Runs the rules over the added lines.
function reviewDiff(files, rules) {
  const findings = [];
  for (const f of files) {
    for (const a of f.added) {
      for (const r of rules) {
        if (r.check(a.text)) findings.push({ id: f.file + ":" + a.line + ":" + r.id, file: f.file, line: a.line, rule: r.id, severity: r.severity, message: r.message, text: a.text.trim() });
      }
    }
  }
  return findings.sort((a, b) => SEVERITY_ORDER[a.severity] - SEVERITY_ORDER[b.severity] || a.file.localeCompare(b.file) || a.line - b.line);
}

// How risky is this change?
function riskScore(findings, stats) {
  const score = Math.min(100, findings.reduce((s, f) => s + POINTS[f.severity], 0) + Math.floor(stats.added / 50));
  return { score, level: score < 10 ? "low" : score < 30 ? "medium" : "high" };
}

// Records a dismissal (pure).
function dismiss(dismissed, id, reason) {
  if (String(reason || "").trim().length < 5) throw new Error("Explain why this finding can be dismissed (5+ characters).");
  return { ...dismissed, [id]: String(reason).trim() };
}

// Findings still open.
function openFindings(findings, dismissed) {
  return findings.filter((f) => !Object.hasOwn(dismissed, f.id));
}

// The review decision.
function decide(open) {
  const count = (sev) => open.filter((f) => f.severity === sev).length;
  const words = (n, one) => n + " " + one + (n === 1 ? "" : "s");
  if (count("error")) return { decision: "Request changes", reason: words(count("error"), "error") + " must be fixed." };
  if (count("warning")) return { decision: "Comment", reason: words(count("warning"), "warning") + " to consider." };
  return { decision: "Approve", reason: open.length ? words(open.length, "note") + "." : "No open findings." };
}

// The review as Markdown.
function reviewMarkdown(open, result) {
  const lines = ["## Review: " + result.decision, "", result.reason];
  if (open.length) lines.push("", ...open.map((f) => "- **" + f.file + ":" + f.line + "** (" + f.severity + ") " + f.message));
  return lines.join("\n");
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { DIFF, SEVERITY_ORDER, POINTS, RULES, parseDiff, diffStats, createRule, reviewDiff, riskScore, dismiss, openFindings, decide, reviewMarkdown };
}
