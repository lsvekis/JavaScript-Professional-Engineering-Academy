"""Project 01 · Interactive Tip Calculator (Level 1). Learners write the logic (tip.js);
the page wiring (app.js) is provided because DOM programming is taught in Level 3."""
import json, os, shutil
from authoring import w, d, REPO

ROOT = os.path.join(REPO, "projects/project-01-interactive-tip-calculator")

HTML = d('''
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Tip Calculator</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <main class="tip-app">
    <h1>Tip Calculator</h1>
    <form id="tip-form" novalidate>
      <div class="field">
        <label for="bill">Bill amount ($)</label>
        <input id="bill" name="bill" inputmode="decimal" autocomplete="off" aria-describedby="bill-error" value="80">
        <p id="bill-error" class="error" aria-live="polite"></p>
      </div>
      <div class="field">
        <label for="percent">Tip (%)</label>
        <input id="percent" name="percent" inputmode="decimal" autocomplete="off" aria-describedby="percent-error" value="15">
        <p id="percent-error" class="error" aria-live="polite"></p>
      </div>
      <div class="field">
        <label for="people">Number of people</label>
        <input id="people" name="people" inputmode="numeric" autocomplete="off" aria-describedby="people-error" value="2">
        <p id="people-error" class="error" aria-live="polite"></p>
      </div>
      <button type="submit">Calculate</button>
    </form>
    <section aria-labelledby="result-h">
      <h2 id="result-h">Result</h2>
      <dl class="result">
        <dt>Tip</dt><dd id="tip">–</dd>
        <dt>Total</dt><dd id="total">–</dd>
        <dt>Per person</dt><dd id="per-person">–</dd>
      </dl>
      <p id="status" role="status"></p>
    </section>
  </main>
  <script src="tip.js"></script>
  <script src="app.js"></script>
</body>
</html>
''')
CSS = d('''
.tip-app { max-width: 460px; margin: 0 auto; font: 16px/1.5 system-ui, sans-serif; color: #1b1f2a; }
h1 { font-size: 1.6rem; margin: .2em 0 .6em; }
.field { display: grid; gap: 4px; margin-bottom: 10px; }
label { font-weight: 600; }
input { font: inherit; padding: 6px 8px; border: 1px solid #b9c1cf; border-radius: 8px; }
input[aria-invalid="true"] { border-color: #b3261e; }
.error { color: #b3261e; margin: 0; min-height: 1.2em; font-size: .9rem; }
button { font: inherit; font-weight: 600; padding: 8px 16px; border-radius: 8px; border: 0; background: #2f5bd3; color: #fff; cursor: pointer; }
button:focus-visible, input:focus-visible { outline: 3px solid #2f5bd3; outline-offset: 2px; }
.result { display: grid; grid-template-columns: 1fr auto; gap: 4px 16px; }
.result dd { margin: 0; text-align: right; font-variant-numeric: tabular-nums; font-weight: 700; }
''')
APP = d('''
// app.js · connects the page to the logic in tip.js. Provided complete: you will write code like
// this yourself in Level 3 (DOM, events and forms). Your work for this project is in tip.js.
function formatMoney(amount) {
  return "$" + amount.toFixed(2);
}

function showErrors(errors) {
  for (const name of ["bill", "percent", "people"]) {
    const input = document.querySelector("#" + name);
    const message = errors[name] || "";
    document.querySelector("#" + name + "-error").textContent = message;
    input.setAttribute("aria-invalid", message ? "true" : "false");
  }
}

function showResult(bill, percent, people) {
  const tip = calculateTip(bill, percent);
  const total = totalWithTip(bill, percent);
  document.querySelector("#tip").textContent = formatMoney(tip);
  document.querySelector("#total").textContent = formatMoney(total);
  document.querySelector("#per-person").textContent = formatMoney(splitAmount(total, people));
  document.querySelector("#status").textContent = "Calculated for " + people + (people === 1 ? " person." : " people.");
}

document.querySelector("#tip-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const form = event.target;
  const result = validateInputs(form.bill.value, form.percent.value, form.people.value);
  showErrors(result.errors);
  if (!result.ok) {
    document.querySelector("#status").textContent = "Please fix the highlighted fields.";
    return;
  }
  showResult(result.values.bill, result.values.percent, result.values.people);
});
''')

HEAD = '''// tip.js · the tip calculator's logic. Pure functions: no page access, so they can be tested.
function roundMoney(amount) {
  return Math.round(amount * 100) / 100;
}
'''
CALC = '''
// Tip for a bill at a percentage, rounded to cents.
function calculateTip(bill, percent) {
  return roundMoney(bill * percent / 100);
}
'''
CALC_TODO = '''
// Tip for a bill at a percentage, rounded to cents.
function calculateTip(bill, percent) {
  // TODO (stage 1): return the tip, rounded with roundMoney
}
'''
TOTAL = '''
// Bill plus tip.
function totalWithTip(bill, percent) {
  return roundMoney(bill + calculateTip(bill, percent));
}

// Each person's share, rounded UP to the next cent so the group never pays less than the total.
// Math.round first removes floating-point noise (89.1 * 100 is 8909.999999999999).
function splitAmount(total, people) {
  return Math.ceil(Math.round(total * 100) / people) / 100;
}
'''
TOTAL_TODO = '''
// Bill plus tip.
function totalWithTip(bill, percent) {
  // TODO (stage 2): return bill plus the tip, rounded
}

// Each person's share, rounded UP to the next cent so the group never pays less than the total.
function splitAmount(total, people) {
  // TODO (stage 2): divide the total (in cents) by people, round up, convert back to dollars
}
'''
VALID = '''
// Checks the three form fields. Form values are always text, so they are converted and checked here.
// Returns { ok, errors: { bill?, percent?, people? }, values: { bill, percent, people } }.
function validateInputs(billText, percentText, peopleText) {
  const errors = {};
  const bill = Number(billText);
  const percent = Number(percentText);
  const people = Number(peopleText);
  if (billText.trim() === "" || !Number.isFinite(bill) || bill <= 0) {
    errors.bill = "Enter a bill amount greater than 0.";
  } else if (bill > 100000) {
    errors.bill = "Enter a bill of 100,000 or less.";
  }
  if (percentText.trim() === "" || !Number.isFinite(percent) || percent < 0 || percent > 100) {
    errors.percent = "Enter a tip from 0 to 100.";
  }
  if (!Number.isInteger(people) || people < 1 || people > 50 || peopleText.trim() === "") {
    errors.people = "Enter a whole number of people from 1 to 50.";
  }
  return { ok: Object.keys(errors).length === 0, errors, values: { bill, percent, people } };
}
'''
VALID_TODO = '''
// Checks the three form fields. Form values are always text, so they are converted and checked here.
// Returns { ok, errors: { bill?, percent?, people? }, values: { bill, percent, people } }.
function validateInputs(billText, percentText, peopleText) {
  const errors = {};
  const bill = Number(billText);
  const percent = Number(percentText);
  const people = Number(peopleText);
  // TODO (stage 3): add a message to errors.bill, errors.percent or errors.people when a rule is broken:
  //   bill: a number greater than 0 and at most 100000
  //   percent: a number from 0 to 100
  //   people: a whole number from 1 to 50
  return { ok: Object.keys(errors).length === 0, errors, values: { bill, percent, people } };
}
'''
EXPORTS = '''
if (typeof module !== "undefined" && module.exports) {
  module.exports = { roundMoney, calculateTip, totalWithTip, splitAmount, validateInputs };
}
'''
def tip(c, t, v): return d(HEAD + (CALC if c else CALC_TODO) + (TOTAL if t else TOTAL_TODO) + (VALID if v else VALID_TODO) + EXPORTS)
V0, V1, V2, V3 = tip(0, 0, 0), tip(1, 0, 0), tip(1, 1, 0), tip(1, 1, 1)

LOGIC = [
 {"name": "calculateTip(80, 15) is 12", "kind": "value", "expr": "calculateTip(80, 15)", "expect": 12, "stage": 1},
 {"name": "calculateTip rounds to cents", "kind": "value", "expr": "calculateTip(33.33, 18)", "expect": 6, "stage": 1},
 {"name": "A 0% tip is 0", "kind": "value", "expr": "calculateTip(50, 0)", "expect": 0, "hidden": True, "stage": 1},
 {"name": "totalWithTip(80, 15) is 92", "kind": "value", "expr": "totalWithTip(80, 15)", "expect": 92, "stage": 2},
 {"name": "splitAmount(92, 2) is 46", "kind": "value", "expr": "splitAmount(92, 2)", "expect": 46, "stage": 2},
 {"name": "splitAmount rounds up so the group covers the bill", "kind": "value", "expr": "splitAmount(100, 3)", "expect": 33.34, "stage": 2},
 {"name": "splitAmount is not fooled by floating-point noise", "kind": "value", "expr": "splitAmount(89.1, 1)", "expect": 89.1, "hidden": True, "stage": 2},
 {"name": "Valid inputs are accepted and converted to numbers", "kind": "value", "expr": "validateInputs('80', '15', '2')", "expect": {"ok": True, "errors": {}, "values": {"bill": 80, "percent": 15, "people": 2}}, "stage": 3},
 {"name": "An empty bill is rejected", "kind": "value", "expr": "validateInputs('', '15', '2').errors.bill", "expect": "Enter a bill amount greater than 0.", "stage": 3},
 {"name": "Text in the bill field is rejected", "kind": "value", "expr": "validateInputs('abc', '15', '2').ok", "expect": False, "stage": 3},
 {"name": "A tip over 100% is rejected (boundary)", "kind": "value", "expr": "[validateInputs('80', '100', '2').ok, validateInputs('80', '100.5', '2').ok]", "expect": [True, False], "stage": 3},
 {"name": "People must be a whole number from 1 to 50", "kind": "value", "expr": "[validateInputs('80', '15', '0').ok, validateInputs('80', '15', '2.5').ok, validateInputs('80', '15', '50').ok, validateInputs('80', '15', '51').ok]", "expect": [False, False, True, False], "stage": 3},
 {"name": "Several problems are reported together", "kind": "value", "expr": "Object.keys(validateInputs('-5', 'x', '0').errors).sort()", "expect": ["bill", "people", "percent"], "hidden": True, "stage": 3},
]
UI = [
 {"name": "Acceptance: the default values give tip $12.00, total $92.00, $46.00 each", "kind": "check", "code": "document.querySelector('#tip-form').requestSubmit(); const t = (s) => document.querySelector(s).textContent; return t('#tip') === '$12.00' && t('#total') === '$92.00' && t('#per-person') === '$46.00'", "expectText": "$12.00 / $92.00 / $46.00"},
 {"name": "Acceptance: $100 with 0% tip for 3 people is $33.34 each", "kind": "check", "code": "const f = document.querySelector('#tip-form'); f.bill.value = '100'; f.percent.value = '0'; f.people.value = '3'; f.requestSubmit(); return document.querySelector('#per-person').textContent === '$33.34'", "expectText": "#per-person $33.34"},
 {"name": "Acceptance: an invalid bill shows an error next to the field", "kind": "check", "code": "const f = document.querySelector('#tip-form'); f.bill.value = 'ten'; f.requestSubmit(); return document.querySelector('#bill-error').textContent === 'Enter a bill amount greater than 0.' && f.bill.getAttribute('aria-invalid') === 'true'", "expectText": "#bill-error message and aria-invalid=true"},
 {"name": "Acceptance: fixing the field clears the error", "kind": "check", "code": "const f = document.querySelector('#tip-form'); f.bill.value = '50'; f.percent.value = '15'; f.people.value = '1'; f.requestSubmit(); return document.querySelector('#bill-error').textContent === '' && document.querySelector('#total').textContent === '$57.50'", "expectText": "no error, #total $57.50"},
]
def files(v): return {"index.html": HTML, "style.css": CSS, "tip.js": v, "app.js": APP}
STAGES = [
 dict(n=1, slug="calculate-the-tip", title="Calculate the tip", env="dom", level=1, lessons=["lesson-008", "lesson-021", "lesson-023"], goal="Write calculateTip so the app can show the tip for a bill.", concepts=["functions", "return values", "arithmetic"], scripts=["tip.js", "app.js"],
      steps=["Discover the problem: splitting a restaurant bill fairly, with a tip.", "Review the requirements and explore the completed app (Explore Finished App).", "Inspect the starter files: index.html, style.css, tip.js (your work) and app.js (provided).", "Define the data: a bill and a percentage are numbers; the tip is money rounded to cents.", "Implement calculateTip in tip.js and run the logic tests."],
      starter=files(V0), complete=files(V1), tests=[t for t in LOGIC if t["stage"] == 1]),
 dict(n=2, slug="total-and-split", title="Total and split", env="dom", level=1, lessons=["lesson-022", "lesson-023", "lesson-025"], goal="Add the total and each person's share, rounding the share up to the next cent.", concepts=["combining functions", "rounding", "floating point"], scripts=["tip.js", "app.js"],
      steps=["Implement totalWithTip using calculateTip.", "Implement splitAmount so three people splitting $100 pay $33.34 each.", "Connect behaviour: press Run App and Calculate, and check the three results.", "Investigate a failure: splitAmount(89.1, 1) returns 89.11 if you skip Math.round. Find out why with console.log(89.1 * 100)."],
      starter=files(V1), complete=files(V2), tests=[t for t in LOGIC if t["stage"] <= 2]),
 dict(n=3, slug="validate-and-finish", title="Validate and finish", env="dom", level=1, lessons=["lesson-010", "lesson-012", "lesson-013"], goal="Reject impossible input with clear messages, then test the whole app.", concepts=["type conversion", "conditions", "boundary values", "acceptance tests"], scripts=["tip.js", "app.js"],
      steps=["Handle invalid input: implement the three rules in validateInputs.", "Write and run tests: run the logic tests, then the acceptance tests against the page.", "Refactor: give each rule a clear name or comment; the tests prove behaviour did not change.", "Complete and extend: try an extension challenge.", "Document and export: download the project ZIP and update the README with what you built."],
      starter=files(V2), complete=files(V3), tests=UI, logicTests=LOGIC),
]
NODE_TEST = d('''
// Run with: node --test   (Node 18+, no dependencies)
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const tip = require(path.join(__dirname, "../solution/tip.js"));

test("tip, total and split for the default values", () => {
  assert.equal(tip.calculateTip(80, 15), 12);
  assert.equal(tip.totalWithTip(80, 15), 92);
  assert.equal(tip.splitAmount(92, 2), 46);
});
test("split rounds up to cover the bill", () => {
  assert.equal(tip.splitAmount(100, 3), 33.34);
  assert.equal(tip.splitAmount(89.1, 1), 89.1);
});
test("validation boundaries", () => {
  assert.equal(tip.validateInputs("80", "100", "50").ok, true);
  assert.equal(tip.validateInputs("80", "100.5", "2").ok, false);
  assert.equal(tip.validateInputs("80", "15", "51").ok, false);
  assert.equal(tip.validateInputs("0", "15", "2").ok, false);
});
''')

def write():
    for sub in ("checkpoints", "solution", "starter"):
        p = os.path.join(ROOT, sub)
        if os.path.isdir(p): shutil.rmtree(p)
    meta = []
    for s in STAGES:
        sdir = "checkpoints/stage-%02d-%s" % (s["n"], s["slug"])
        for kind in ("starter", "complete"):
            for fn, txt in s[kind].items(): w(os.path.join(ROOT, sdir, kind, fn), txt)
        t = {"stage": s["n"], "runtime": "dom", "tests": [{k: v for k, v in x.items() if k != "stage"} for x in s["tests"]]}
        if s.get("logicTests"): t["logicTests"] = [{k: v for k, v in x.items() if k != "stage"} for x in s["logicTests"]]
        w(os.path.join(ROOT, sdir, "tests.json"), json.dumps(t, indent=2))
        w(os.path.join(ROOT, sdir, "README.md"), "# Stage %d · %s\n\n%s\n\n**Builds on lessons:** %s\n\n## Steps\n\n%s\n\n`starter/` is where this stage begins; `complete/` is the finished stage. Open `complete/index.html` in a browser to use it without the website.\n" % (s["n"], s["title"], s["goal"], ", ".join(s["lessons"]), "\n".join("%d. %s" % (i + 1, x) for i, x in enumerate(s["steps"]))))
        m = {k: v for k, v in s.items() if k not in ("starter", "complete", "tests", "logicTests")}
        m.update({"dir": sdir, "starterFiles": sorted(s["starter"]), "completeFiles": sorted(s["complete"])})
        meta.append(m)
    for fn, txt in STAGES[0]["starter"].items(): w(os.path.join(ROOT, "starter", fn), txt)
    for fn, txt in STAGES[-1]["complete"].items(): w(os.path.join(ROOT, "solution", fn), txt)
    w(os.path.join(ROOT, "tests/tip.test.js"), NODE_TEST)
    w(os.path.join(ROOT, "tests/README.md"), "# Tests\n\n- `tip.test.js`: Node.js unit tests for `solution/tip.js`. Run `node --test` from the project folder (Node 18+).\n- `checkpoints/stage-*/tests.json`: the checks the website runs for each stage. Stage 3 adds page acceptance tests.\n")
    w(os.path.join(ROOT, "sample-data/cases.json"), json.dumps([{"bill": 80, "percent": 15, "people": 2, "tip": 12, "total": 92, "perPerson": 46}, {"bill": 100, "percent": 0, "people": 3, "tip": 0, "total": 100, "perPerson": 33.34}, {"bill": 50, "percent": 15, "people": 2, "tip": 7.5, "total": 57.5, "perPerson": 28.75}, {"bill": 33.33, "percent": 18, "people": 1, "tip": 6, "total": 39.33, "perPerson": 39.33}], indent=2))
    project = {
     "id": "project-01", "title": "Interactive Tip Calculator", "level": 1, "runtime": "browser", "version": "1.0.0",
     "summary": "A tip calculator that splits a bill fairly: you write and test the logic, the page is provided.",
     "problem": "Friends splitting a restaurant bill want the tip, the total and each person's share, and nobody wants to pay a cent too little or too much. Typing mistakes such as an empty field or 2.5 people must be caught with a clear message.",
     "scope": "Level 1 covers values, decisions and functions, so you write tip.js. The page code (app.js) is provided and explained; you will write that kind of code yourself in Level 3.",
     "requirements": ["Calculate the tip for a bill and a tip percentage, rounded to cents.", "Show the bill plus tip as the total.", "Split the total between 1 and 50 people, rounding each share up to the next cent.", "Reject an empty, non-numeric, zero or negative bill, and bills over 100,000.", "Reject tips outside 0–100% and people counts that are not whole numbers from 1 to 50.", "Show every error next to its field, announced to screen readers.", "Keep the logic in pure functions that can be tested without the page."],
     "userStories": ["As a diner, I want to enter the bill, tip and number of people and see what each person pays.", "As a diner, I want to be told which field is wrong if I make a typing mistake.", "As a developer, I want the calculations covered by tests so I can change them safely."],
     "acceptance": ["Bill 80, tip 15%, 2 people shows Tip $12.00, Total $92.00, Per person $46.00.", "Bill 100, tip 0%, 3 people shows $33.34 per person.", "Bill 'ten' shows 'Enter a bill amount greater than 0.' next to the bill field."],
     "architecture": {"layers": [{"name": "Page", "file": "index.html + style.css", "role": "Form with labelled inputs, error messages and results."}, {"name": "Logic", "file": "tip.js", "role": "Pure functions: calculateTip, totalWithTip, splitAmount, validateInputs. Your work."}, {"name": "Wiring", "file": "app.js", "role": "Reads the form on submit, calls validateInputs, shows errors or results. Provided."}], "flow": "Submit → validateInputs(text) → errors? show them : calculateTip / totalWithTip / splitAmount → format and display"},
     "stages": meta,
     "files": {"starter": sorted(STAGES[0]["starter"]), "solution": sorted(STAGES[-1]["complete"])},
     "tests": {"browser": "checkpoints/stage-*/tests.json", "node": "tests/tip.test.js"},
     "sampleData": ["sample-data/cases.json"],
     "troubleshooting": [{"problem": "The result shows $NaN.", "fix": "A function returned undefined or a value is text. Check every function has a return statement; run the logic tests to see which one."}, {"problem": "Per person is one cent too high for some totals.", "fix": "total * 100 can be slightly above a whole number (floating point). Round it with Math.round before Math.ceil."}, {"problem": "Calculate shows nothing and no error.", "fix": "Open the console panel: an error in tip.js stops app.js too. Fix the first error reported."}],
     "extensions": ["Add tip buttons for 10%, 15% and 20% that fill the tip field.", "Show how much each person tips as well as what they pay in total.", "Round each share to the nearest 5 cents for cash, and add tests for the new rounding rule."],
     "prompts": ["Context: I am completing the academy's Tip Calculator, stage 2. Task: explain why splitAmount(89.1, 1) can return 89.11 without Math.round. Constraints: explain floating point in plain language; do not rewrite my function. Expected behaviour: I can explain the bug and fix it myself. Testing: suggest two more totals that would expose it.", "Context: My validateInputs function passes the visible tests. Task: list boundary inputs I should test for bill, tip and people. Constraints: do not write the implementation. Expected behaviour: every rule is tested just inside and just outside its limit. Testing: give each case as input and expected ok value.", "Context: I want to add preset tip buttons. Task: help me plan the change. Constraints: keep tip.js free of page code; existing tests must pass. Expected behaviour: a button fills the tip field and recalculates. Testing: describe an acceptance test for one button."],
    }
    w(os.path.join(ROOT, "project.json"), json.dumps(project, indent=2, ensure_ascii=False))
    print("project-01 written")

if __name__ == "__main__":
    write()
