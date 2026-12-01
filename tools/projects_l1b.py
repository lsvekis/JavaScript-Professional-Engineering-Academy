"""Level 1 projects 3–6."""
from project_kit import sec, prompts

SCOPE = "Level 1 covers values, decisions, loops and functions, so you write the logic file. The page code (app.js) is provided and explained; you will write that kind of code yourself in Level 3."
WIRING = "connects the page to the logic file. Provided complete: you will write code like this in Level 3."

def field(id_, label, value, extra=""):
    return '<div class="field"><label for="%s">%s</label><input id="%s" name="%s" inputmode="decimal" value="%s" aria-describedby="%s-error"%s><p id="%s-error" class="error" aria-live="polite"></p></div>' % (id_, label, id_, id_, value, id_, extra, id_)

# ---------------------------------------------------------------- Project 3
P03 = dict(
 number=3, level=1, appTitle="Personal Budget Calculator", logicFile="budget.js",
 logicIntro="budget logic. Pure functions: no page access, so they can be tested.", appIntro=WIRING,
 summary="Turn an hourly wage and monthly expenses into a budget: what is left, a status, the 50/30/20 split and how long a savings goal will take.",
 problem="A student with a part-time job wants to know whether their wage covers rent, food and transport, how much they could save, and how many months it would take to reach a goal such as a new laptop. Mistyped amounts must be caught.",
 scope=SCOPE,
 requirements=["Estimate monthly income from an hourly rate and weekly hours (52 weeks ÷ 12 months), rounded to cents.", "Add the four expense amounts and show what remains.", "Show a status: Over budget, Tight (less than 10% of income left) or Healthy.", "Show the 50/30/20 amounts for needs, wants and savings.", "Count the months needed to reach a savings goal, or say it is not reachable.", "Reject empty, non-numeric and negative amounts with a message next to the field."],
 userStories=["As a student, I want to see what is left each month after my bills.", "As a saver, I want to know how many months until I can afford my goal.", "As a developer, I want each calculation tested on its own."],
 acceptance=["$18/hour for 20 hours a week gives $1,560.00 of monthly income.", "Expenses of 700 + 300 + 100 + 150 leave $310.00 and the status Healthy.", "Saving $310 a month reaches a $1,000 goal in 4 months.", "An expense of '-5' shows 'Enter an amount of 0 or more.'"],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Income, expense and goal fields with the summary."}, {"name": "Logic", "file": "budget.js", "role": "Income, totals, status, 50/30/20, months to goal and validation. Your work."}, {"name": "Wiring", "file": "app.js", "role": "Reads the form, validates every field and shows the summary. Provided."}],
 flow="Submit → parseAmount for each field → errors? show them : monthlyIncome → totalExpenses → remaining → budgetStatus / ruleAmount / monthsToGoal → display",
 html='''
<main class="app">
  <h1>Personal Budget Calculator</h1>
  <form id="budget-form" novalidate>
    <fieldset><legend>Income</legend><div class="row">
      %s
      %s
    </div></fieldset>
    <fieldset><legend>Monthly expenses</legend><div class="row">
      %s
      %s
      %s
      %s
    </div></fieldset>
    <div class="row">%s</div>
    <button type="submit">Calculate budget</button>
  </form>
  <h2>Summary</h2>
  <dl class="result">
    <dt>Monthly income</dt><dd id="income">–</dd>
    <dt>Expenses</dt><dd id="expenses">–</dd>
    <dt>Left over</dt><dd id="left">–</dd>
    <dt>Status</dt><dd id="status">–</dd>
    <dt>50/30/20: needs · wants · savings</dt><dd id="rule">–</dd>
    <dt>Savings goal</dt><dd id="goal-result">–</dd>
  </dl>
  <p id="message" role="status"></p>
</main>
''' % (field("rate", "Hourly rate ($)", "18"), field("hours", "Hours per week", "20"), field("rent", "Rent", "700"), field("food", "Food", "300"), field("transport", "Transport", "100"), field("other", "Other", "150"), field("goal", "Savings goal ($)", "1000")),
 css="fieldset { border: 1px solid #dde2ea; border-radius: 10px; margin: 0 0 10px; }\n.row .field { width: 130px; }\n#status.Healthy { color: #1f7a3a; } #status.Tight { color: #a05a00; } #status.Over { color: #b3261e; }",
 logic=[
  sec(0, "", '''
// Rounds money to cents. Provided.
function roundMoney(amount) {
  return Math.round(amount * 100) / 100;
}
'''),
  sec(0, "", '''
// Formats money as $1,234.50. Provided.
function formatMoney(amount) {
  return "$" + amount.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
}
'''),
  sec(1, "hourly rate × hours per week × 52 weeks ÷ 12 months, rounded with roundMoney", '''
// Average monthly income from an hourly rate and weekly hours.
function monthlyIncome(hourlyRate, hoursPerWeek) {
  return roundMoney(hourlyRate * hoursPerWeek * 52 / 12);
}
''', ret="0"),
  sec(1, "add the four amounts and round", '''
// Total of the four monthly expenses.
function totalExpenses(rent, food, transport, other) {
  return roundMoney(rent + food + transport + other);
}
''', ret="0"),
  sec(1, "income minus expenses, rounded (it can be negative)", '''
// What is left after expenses (negative when overspending).
function remaining(income, expenses) {
  return roundMoney(income - expenses);
}
''', ret="0"),
  sec(2, 'return "Over budget", "Tight" (less than 10% of income left) or "Healthy"', '''
// Budget status from income and expenses.
function budgetStatus(income, expenses) {
  const left = income - expenses;
  if (left < 0) return "Over budget";
  if (left < income * 0.1) return "Tight";
  return "Healthy";
}
''', ret='""'),
  sec(2, 'use a switch: "needs" is 50%, "wants" 30%, "savings" 20% of income; anything else is 0', '''
// The 50/30/20 rule: the amount for "needs", "wants" or "savings".
function ruleAmount(income, kind) {
  switch (kind) {
    case "needs": return roundMoney(income * 0.5);
    case "wants": return roundMoney(income * 0.3);
    case "savings": return roundMoney(income * 0.2);
    default: return 0;
  }
}
''', ret="0"),
  sec(2, "percentage of income saved, rounded to one decimal; 0 when income is 0 or less", '''
// Percentage of income that is saved, to one decimal place.
function savingsRate(income, saved) {
  if (income <= 0) return 0;
  return Math.round(saved / income * 1000) / 10;
}
''', ret="0"),
  sec(3, "count months with a while loop until the saved total reaches the goal; return -1 if monthlySaving is 0 or less", '''
// Months of saving needed to reach a goal (-1 when nothing is saved each month).
function monthsToGoal(goal, monthlySaving) {
  if (monthlySaving <= 0) return -1;
  let saved = 0;
  let months = 0;
  while (saved < goal) {
    saved += monthlySaving;
    months++;
  }
  return months;
}
''', ret="-1"),
  sec(3, "convert the text; reject empty text, non-numbers and negative amounts", '''
// Checks one amount typed in a field. Returns { ok: true, value } or { ok: false, error }.
function parseAmount(text) {
  const value = Number(text);
  if (text.trim() === "" || !Number.isFinite(value)) return { ok: false, error: "Enter a number." };
  if (value < 0) return { ok: false, error: "Enter an amount of 0 or more." };
  return { ok: true, value };
}
''', ret="{ ok: true, value: Number(text) }"),
 ],
 app=[sec(0, "", '''
const form = document.querySelector("#budget-form");
const names = ["rate", "hours", "rent", "food", "transport", "other", "goal"];
const show = (id, text) => { document.querySelector("#" + id).textContent = text; };

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const v = {};
  let ok = true;
  for (const name of names) {
    const r = parseAmount(form[name].value);
    document.querySelector("#" + name + "-error").textContent = r.ok ? "" : r.error;
    form[name].setAttribute("aria-invalid", String(!r.ok));
    if (r.ok) v[name] = r.value; else ok = false;
  }
  if (!ok) { show("message", "Please fix the highlighted fields."); return; }
  const income = monthlyIncome(v.rate, v.hours);
  const expenses = totalExpenses(v.rent, v.food, v.transport, v.other);
  const left = remaining(income, expenses);
  const status = budgetStatus(income, expenses);
  show("income", formatMoney(income));
  show("expenses", formatMoney(expenses));
  show("left", formatMoney(left));
  show("status", status);
  document.querySelector("#status").className = status.split(" ")[0];
  show("rule", [ruleAmount(income, "needs"), ruleAmount(income, "wants"), ruleAmount(income, "savings")].map(formatMoney).join(" · "));
  const months = monthsToGoal(v.goal, left);
  show("goal-result", months === -1 ? "Not reachable: nothing is left to save" : months + (months === 1 ? " month" : " months") + " (saving " + savingsRate(income, left) + "% of income)");
  show("message", "Budget updated.");
});
''')],
 tests=[
  dict(stage=1, name="$18/hour for 20 hours a week is $1,560 a month", kind="value", expr="monthlyIncome(18, 20)", expect=1560),
  dict(stage=1, name="Monthly income is rounded to cents", kind="value", expr="monthlyIncome(15.5, 13)", expect=873.17),
  dict(stage=1, name="Expenses are added", kind="value", expr="totalExpenses(700, 300, 100, 150)", expect=1250),
  dict(stage=1, name="Expenses with cents do not show floating-point noise", kind="value", expr="totalExpenses(0.1, 0.2, 0, 0)", expect=0.3, hidden=True),
  dict(stage=1, name="Remaining can be negative", kind="value", expr="[remaining(1560, 1250), remaining(1000, 1200.5)]", expect=[310, -200.5]),
  dict(stage=2, name="Status at the boundaries", kind="value", expr="[budgetStatus(1000, 1001), budgetStatus(1000, 901), budgetStatus(1000, 900), budgetStatus(1000, 0)]", expect=["Over budget", "Tight", "Healthy", "Healthy"]),
  dict(stage=2, name="50/30/20 amounts", kind="value", expr="[ruleAmount(1560, 'needs'), ruleAmount(1560, 'wants'), ruleAmount(1560, 'savings')]", expect=[780, 468, 312]),
  dict(stage=2, name="An unknown rule category is 0", kind="value", expr="ruleAmount(1560, 'fun')", expect=0),
  dict(stage=2, name="Savings rate to one decimal; 0 with no income", kind="value", expr="[savingsRate(1560, 310), savingsRate(0, 50)]", expect=[19.9, 0]),
  dict(stage=3, name="Saving $310 a month reaches $1,000 in 4 months", kind="value", expr="monthsToGoal(1000, 310)", expect=4),
  dict(stage=3, name="An exact multiple takes exactly that many months", kind="value", expr="monthsToGoal(900, 300)", expect=3),
  dict(stage=3, name="Nothing saved means not reachable (no endless loop)", kind="value", expr="[monthsToGoal(500, 0), monthsToGoal(500, -20)]", expect=[-1, -1]),
  dict(stage=3, name="A goal of 0 is already reached", kind="value", expr="monthsToGoal(0, 100)", expect=0, hidden=True),
  dict(stage=3, name="Valid amounts become numbers", kind="value", expr="parseAmount(' 12.50 ')", expect={"ok": True, "value": 12.5}),
  dict(stage=3, name="Empty, text and negative amounts are rejected", kind="value", expr="[parseAmount('').error, parseAmount('ten').error, parseAmount('-5').error]", expect=["Enter a number.", "Enter a number.", "Enter an amount of 0 or more."]),
  dict(stage=3, name="Zero is allowed", kind="value", expr="parseAmount('0').ok", expect=True),
 ],
 ui=[
  dict(stage=3, name="Acceptance: the default budget", kind="check", code="document.querySelector('#budget-form').requestSubmit(); const t = (s) => document.querySelector(s).textContent; return t('#income') === '$1,560.00' && t('#left') === '$310.00' && t('#status') === 'Healthy' && t('#goal-result').startsWith('4 months')", expectText="$1,560.00 income, $310.00 left, Healthy, 4 months"),
  dict(stage=3, name="Acceptance: overspending shows Over budget and a negative amount", kind="check", code="const f = document.querySelector('#budget-form'); f.rent.value = '1500'; f.requestSubmit(); return document.querySelector('#status').textContent === 'Over budget' && document.querySelector('#left').textContent === '$-490.00' && document.querySelector('#goal-result').textContent.startsWith('Not reachable')", expectText="Over budget, $-490.00, Not reachable"),
  dict(stage=3, name="Acceptance: a negative expense shows an error next to the field", kind="check", code="const f = document.querySelector('#budget-form'); f.rent.value = '700'; f.food.value = '-5'; f.requestSubmit(); return document.querySelector('#food-error').textContent === 'Enter an amount of 0 or more.' && f.food.getAttribute('aria-invalid') === 'true'", expectText="#food-error message"),
 ],
 stages=[
  dict(n=1, slug="income-and-expenses", title="Income and expenses", lessons=["lesson-006", "lesson-008", "lesson-023"], goal="Calculate monthly income, total expenses and what remains.", concepts=["variables", "arithmetic", "rounding money", "return values"],
       steps=["Discover the problem: does the wage cover the bills?", "Explore the finished app, then load the starter.", "Implement monthlyIncome, totalExpenses and remaining with roundMoney.", "Run the tests, including the hidden 0.1 + 0.2 case."]),
  dict(n=2, slug="status-and-rules", title="Status and the 50/30/20 rule", lessons=["lesson-013", "lesson-014", "lesson-015"], goal="Classify the budget and split income with the 50/30/20 rule.", concepts=["if/else chains", "switch", "boundaries"],
       steps=["Implement budgetStatus with the three outcomes; test the 10% boundary.", "Implement ruleAmount with a switch.", "Implement savingsRate and guard against dividing by 0.", "Press Run App and check the summary."]),
  dict(n=3, slug="goal-and-validation", title="Savings goal and validation", lessons=["lesson-017", "lesson-020", "lesson-010"], goal="Count the months to a goal with a loop and reject impossible amounts.", concepts=["while loops", "guarding loops", "type conversion", "validation"],
       steps=["Implement monthsToGoal with a while loop; return -1 before the loop when nothing is saved.", "Implement parseAmount.", "Run the logic tests, then the acceptance tests.", "Extend the app with one extension challenge."]),
 ],
 troubleshooting=[("The page freezes after Calculate.", "monthsToGoal loops forever when the monthly saving is 0 or negative. Return -1 before the loop."), ("Totals show 0.30000000000000004.", "Round with roundMoney before returning."), ("Everything shows $NaN.", "A function returned undefined. Check every function has a return statement.")],
 extensions=["Add a second income source (a monthly allowance) to the income.", "Show what share of income each expense uses.", "Let the user choose another rule, such as 70/20/10, and test it."],
 prompts=prompts("Personal Budget Calculator", "explain how to count months with a while loop without risking an endless loop.", "check budgetStatus and parseAmount at every boundary.", "add a second income source."),
 sampleData={"budgets.json": [{"rate": 18, "hours": 20, "rent": 700, "food": 300, "transport": 100, "other": 150, "income": 1560, "left": 310, "status": "Healthy"}, {"rate": 16, "hours": 15, "rent": 900, "food": 250, "transport": 0, "other": 0, "income": 1040, "left": -110, "status": "Over budget"}]},
 demo="document.querySelector('#budget-form').requestSubmit();",
)

# ---------------------------------------------------------------- Project 4
P04 = dict(
 number=4, level=1, appTitle="Grade and Assessment Calculator", logicFile="grades.js",
 logicIntro="grading logic. Pure functions: no page access, so they can be tested.", appIntro=WIRING,
 summary="Turn assessment scores into percentages, a weighted course grade and a letter, and work out the mark needed on the final exam.",
 problem="A learner has three assessments with different weights (assignments, a midterm, a final). They want to see their course percentage so far, the letter grade, and the score they need on the final exam to reach a target. Typos such as a score above the maximum must be caught.",
 scope=SCOPE,
 requirements=["Convert a score out of a maximum into a percentage with one decimal.", "Weight each percentage and add the weights into a course grade.", "Give a letter grade: A (90+), B (80+), C (70+), D (60+) or F, and its grade points.", "Calculate the score needed on the remaining weight to reach a target, or say it is not possible.", "Reject empty, non-numeric, negative scores and scores above the maximum."],
 userStories=["As a learner, I want my course grade so far from the work already marked.", "As a learner, I want to know what I need on the final to get a B.", "As a developer, I want the grade boundaries tested."],
 acceptance=["Scores 45/50 (30%) and 70/100 (30%) give 80% so far over 60% of the course, letter B.", "To reach 80% overall, the final (40%) needs 80%; to reach 95% is not possible.", "A score of 55 out of 50 shows 'The score cannot be more than the maximum.'"],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Three assessment rows, a target and the results."}, {"name": "Logic", "file": "grades.js", "role": "Percentages, weights, letters, needed score and validation. Your work."}, {"name": "Wiring", "file": "app.js", "role": "Reads the rows, validates them and shows the results. Provided."}],
 flow="Submit → parseScore per row → percentage → weightedPoints → courseSoFar → letterGrade / gradePoints → neededOnRemaining → display",
 html='''
<main class="app">
  <h1>Grade and Assessment Calculator</h1>
  <form id="grade-form" novalidate>
    <table>
      <thead><tr><th>Assessment</th><th>Score</th><th>Out of</th><th>Weight %</th></tr></thead>
      <tbody>
        <tr><td>Assignments</td><td><input id="s1" aria-label="Assignments score" value="45" size="5"></td><td><input id="m1" aria-label="Assignments maximum" value="50" size="5"></td><td><input id="w1" aria-label="Assignments weight" value="30" size="4"></td></tr>
        <tr><td>Midterm</td><td><input id="s2" aria-label="Midterm score" value="70" size="5"></td><td><input id="m2" aria-label="Midterm maximum" value="100" size="5"></td><td><input id="w2" aria-label="Midterm weight" value="30" size="4"></td></tr>
      </tbody>
    </table>
    <p class="small muted">The final exam is worth the remaining weight.</p>
    <div class="row"><div class="field"><label for="target">Target course grade %</label><input id="target" value="80" size="5"></div><button type="submit">Calculate</button></div>
    <p id="form-error" class="error" aria-live="polite"></p>
  </form>
  <dl class="result">
    <dt>Percentages</dt><dd id="percents">–</dd>
    <dt>Course grade so far</dt><dd id="so-far">–</dd>
    <dt>Letter (grade points)</dt><dd id="letter">–</dd>
    <dt>Needed on the final</dt><dd id="needed">–</dd>
  </dl>
</main>
''',
 css="td input { width: 70px; }",
 logic=[
  sec(1, "score ÷ max × 100, rounded to one decimal", '''
// Percentage for a score out of a maximum, to one decimal place.
function percentage(score, max) {
  return Math.round(score / max * 1000) / 10;
}
''', ret="0"),
  sec(1, "percent × weight ÷ 100 (the points this assessment adds to the course)", '''
// Course points earned by an assessment: a 90% assessment worth 30% earns 27 points.
function weightedPoints(percent, weight) {
  return percent * weight / 100;
}
''', ret="0"),
  sec(1, "points earned ÷ weight completed × 100, rounded to one decimal; 0 when no weight is completed", '''
// The course grade so far: points earned out of the weight completed, as a percentage.
function courseSoFar(points, weightDone) {
  if (weightDone <= 0) return 0;
  return Math.round(points / weightDone * 1000) / 10;
}
''', ret="0"),
  sec(2, "A for 90 and above, B for 80+, C for 70+, D for 60+, otherwise F", '''
// Letter grade for a percentage.
function letterGrade(percent) {
  if (percent >= 90) return "A";
  if (percent >= 80) return "B";
  if (percent >= 70) return "C";
  if (percent >= 60) return "D";
  return "F";
}
''', ret='""'),
  sec(2, "use a switch: A 4, B 3, C 2, D 1, anything else 0", '''
// Grade points for a letter.
function gradePoints(letter) {
  switch (letter) {
    case "A": return 4;
    case "B": return 3;
    case "C": return 2;
    case "D": return 1;
    default: return 0;
  }
}
''', ret="0"),
  sec(2, "true when the letter is not F", '''
// A course is passed with any letter except F.
function isPassing(percent) {
  return letterGrade(percent) !== "F";
}
''', ret="false"),
  sec(3, "points still needed ÷ remaining weight × 100, rounded to one decimal; -1 when it is above 100 or nothing remains", '''
// Score (as a percentage) needed on the remaining weight to reach a target course grade.
// Returns 0 if the target is already reached and -1 if it is not possible.
function neededOnRemaining(points, weightDone, target) {
  const remainingWeight = 100 - weightDone;
  const stillNeeded = target - points;
  if (stillNeeded <= 0) return 0;
  if (remainingWeight <= 0) return -1;
  const needed = Math.round(stillNeeded / remainingWeight * 1000) / 10;
  return needed > 100 ? -1 : needed;
}
''', ret="0"),
  sec(3, "reject empty or non-numeric text, negative scores and scores above max", '''
// Checks a score typed for an assessment. Returns { ok: true, value } or { ok: false, error }.
function parseScore(text, max) {
  const value = Number(text);
  if (text.trim() === "" || !Number.isFinite(value)) return { ok: false, error: "Enter a number." };
  if (value < 0) return { ok: false, error: "The score cannot be negative." };
  if (value > max) return { ok: false, error: "The score cannot be more than the maximum." };
  return { ok: true, value };
}
''', ret="{ ok: true, value: Number(text) }"),
 ],
 app=[sec(0, "", '''
const form = document.querySelector("#grade-form");
const $ = (id) => document.querySelector("#" + id);

form.addEventListener("submit", (event) => {
  event.preventDefault();
  let points = 0, weightDone = 0, error = "";
  const percents = [];
  for (const i of [1, 2]) {
    const max = Number($("m" + i).value), weight = Number($("w" + i).value);
    const r = parseScore($("s" + i).value, max);
    $("s" + i).setAttribute("aria-invalid", String(!r.ok));
    if (!r.ok) { error = error || "Row " + i + ": " + r.error; continue; }
    const p = percentage(r.value, max);
    percents.push(p + "%");
    points += weightedPoints(p, weight);
    weightDone += weight;
  }
  $("form-error").textContent = error;
  if (error) return;
  const soFar = courseSoFar(points, weightDone);
  const letter = letterGrade(soFar);
  $("percents").textContent = percents.join(" · ");
  $("so-far").textContent = soFar + "% over " + weightDone + "% of the course" + (isPassing(soFar) ? "" : " (not passing yet)");
  $("letter").textContent = letter + " (" + gradePoints(letter) + ")";
  const needed = neededOnRemaining(points, weightDone, Number($("target").value));
  $("needed").textContent = needed === -1 ? "Not possible" : needed === 0 ? "Target already reached" : needed + "%";
});
''')],
 tests=[
  dict(stage=1, name="45 out of 50 is 90%", kind="value", expr="percentage(45, 50)", expect=90),
  dict(stage=1, name="Percentages round to one decimal", kind="value", expr="percentage(2, 3)", expect=66.7),
  dict(stage=1, name="90% worth 30% earns 27 points", kind="value", expr="weightedPoints(90, 30)", expect=27),
  dict(stage=1, name="Course so far from points and completed weight", kind="value", expr="courseSoFar(27 + 21, 60)", expect=80),
  dict(stage=1, name="No completed weight gives 0, not NaN", kind="value", expr="courseSoFar(0, 0)", expect=0, hidden=True),
  dict(stage=2, name="Letter boundaries", kind="value", expr="[90, 89.9, 80, 79.9, 70, 60, 59.9].map(letterGrade)", expect=["A", "B", "B", "C", "C", "D", "F"]),
  dict(stage=2, name="Grade points", kind="value", expr="['A', 'B', 'C', 'D', 'F', '?'].map(gradePoints)", expect=[4, 3, 2, 1, 0, 0]),
  dict(stage=2, name="Passing means any letter but F", kind="value", expr="[isPassing(60), isPassing(59.9)]", expect=[True, False]),
  dict(stage=3, name="Needed on the final for 80%", kind="value", expr="neededOnRemaining(27 + 21, 60, 80)", expect=80),
  dict(stage=3, name="Needed rounds to one decimal", kind="value", expr="neededOnRemaining(47.4, 60, 80)", expect=81.5),
  dict(stage=3, name="An impossible target is -1", kind="value", expr="neededOnRemaining(30, 60, 90)", expect=-1),
  dict(stage=3, name="A reached target needs 0", kind="value", expr="neededOnRemaining(85, 90, 80)", expect=0),
  dict(stage=3, name="Nothing left to take is -1 unless reached", kind="value", expr="[neededOnRemaining(70, 100, 80), neededOnRemaining(85, 100, 80)]", expect=[-1, 0], hidden=True),
  dict(stage=3, name="Valid scores", kind="value", expr="parseScore('50', 50)", expect={"ok": True, "value": 50}),
  dict(stage=3, name="Invalid scores", kind="value", expr="[parseScore('', 50).error, parseScore('-1', 50).error, parseScore('55', 50).error]", expect=["Enter a number.", "The score cannot be negative.", "The score cannot be more than the maximum."]),
 ],
 ui=[
  dict(stage=3, name="Acceptance: the default scores", kind="check", code="document.querySelector('#grade-form').requestSubmit(); const t = (s) => document.querySelector(s).textContent; return t('#percents') === '90% · 70%' && t('#so-far') === '80% over 60% of the course' && t('#letter') === 'B (3)' && t('#needed') === '80%'", expectText="90% · 70%, 80%, B (3), needed 80%"),
  dict(stage=3, name="Acceptance: an impossible target says Not possible", kind="check", code="document.querySelector('#target').value = '95'; document.querySelector('#grade-form').requestSubmit(); return document.querySelector('#needed').textContent === 'Not possible'", expectText="#needed 'Not possible'"),
  dict(stage=3, name="Acceptance: a score above the maximum is reported", kind="check", code="document.querySelector('#s1').value = '55'; document.querySelector('#grade-form').requestSubmit(); return document.querySelector('#form-error').textContent === 'Row 1: The score cannot be more than the maximum.' && document.querySelector('#s1').getAttribute('aria-invalid') === 'true'", expectText="#form-error 'Row 1: …'"),
 ],
 stages=[
  dict(n=1, slug="percentages-and-weights", title="Percentages and weights", lessons=["lesson-008", "lesson-022", "lesson-023"], goal="Turn scores into percentages and weighted points.", concepts=["arithmetic", "parameters", "rounding"],
       steps=["Discover the problem: different assessments count differently.", "Implement percentage, weightedPoints and courseSoFar.", "Run the tests; check courseSoFar with no completed weight."]),
  dict(n=2, slug="letters-and-points", title="Letters and grade points", lessons=["lesson-011", "lesson-013", "lesson-014"], goal="Turn a percentage into a letter and grade points.", concepts=["comparisons", "if/else chains", "switch"],
       steps=["Implement letterGrade; test values just below each boundary.", "Implement gradePoints with a switch and isPassing by reusing letterGrade.", "Press Run App to see the letter on the page."]),
  dict(n=3, slug="final-exam-and-validation", title="Final exam and validation", lessons=["lesson-012", "lesson-015", "lesson-010"], goal="Calculate the score needed on the final and reject impossible scores.", concepts=["decision rules", "edge cases", "validation", "acceptance tests"],
       steps=["Implement neededOnRemaining with its three outcomes.", "Implement parseScore.", "Run the logic tests and the acceptance tests.", "Try an extension challenge."]),
 ],
 troubleshooting=[("The letter for 89.95% is A.", "Round once, in percentage or courseSoFar, and compare the rounded value."), ("Needed shows a number above 100.", "Return -1 when the needed percentage is above 100."), ("The course grade is NaN.", "courseSoFar divided by 0; return 0 when no weight is completed.")],
 extensions=["Add a third marked assessment row.", "Show the letter needed for each target from 60 to 90 in a loop.", "Use plus and minus letters (B+ at 87 and above) and test the new boundaries."],
 prompts=prompts("Grade and Assessment Calculator", "explain how weighted grades work with a worked example.", "check my letter boundaries and my needed-score rules.", "add plus and minus letter grades."),
 sampleData={"grades.json": [{"scores": [[45, 50, 30], [70, 100, 30]], "soFar": 80, "letter": "B", "neededFor80": 80}]},
 demo="document.querySelector('#grade-form').requestSubmit();",
)

# ---------------------------------------------------------------- Project 5
P05 = dict(
 number=5, level=1, appTitle="Unit Conversion Toolkit", logicFile="units.js",
 logicIntro="unit logic. Pure functions: no page access, so they can be tested.", appIntro=WIRING,
 summary="Convert lengths and weights between metric and imperial units, refuse impossible conversions and read quantities typed as text such as '5 km'.",
 problem="A maker following plans from different countries needs quick conversions between millimetres, inches, feet, kilometres, miles, grams, kilograms, pounds and ounces. Converting a length into a weight makes no sense and must be refused, and typing '5 km' should just work.",
 scope=SCOPE,
 requirements=["Convert any length unit (mm, cm, m, km, in, ft, mi) through metres.", "Convert any weight unit (g, kg, oz, lb) through kilograms.", "Refuse conversions between a length and a weight.", "Show results with up to four decimals and no trailing zeros.", "Read a quantity typed as '5 km' or '12.5 lb'."],
 userStories=["As a maker, I want to convert 3 ft to cm.", "As a cook, I want to type '8 oz' and see grams.", "As a developer, I want each unit factor tested."],
 acceptance=["1 mi converts to 1.6093 km.", "8 oz converts to 226.7962 g.", "Converting kg to km shows 'These units measure different things.'", "Typing '5 km' in the quick box converts 5 kilometres."],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Value and unit form, quick text box and result."}, {"name": "Logic", "file": "units.js", "role": "Factors, conversions, categories, formatting and parsing. Your work."}, {"name": "Wiring", "file": "app.js", "role": "Reads the forms and shows results. Provided."}],
 flow="Submit → (parseQuantity) → convertUnits(value, from, to) → formatNumber → display",
 html='''
<main class="app">
  <h1>Unit Conversion Toolkit</h1>
  <form id="unit-form" novalidate>
    <div class="row">
      <div class="field"><label for="amount">Value</label><input id="amount" value="1" size="8" inputmode="decimal"></div>
      <div class="field"><label for="from">From</label><select id="from">%s</select></div>
      <div class="field"><label for="to">To</label><select id="to">%s</select></div>
      <button type="submit">Convert</button>
    </div>
  </form>
  <form id="quick-form" class="row" novalidate>
    <div class="field"><label for="quick">Quick: type a quantity (for example 5 km)</label><input id="quick" value="5 km"></div>
    <div class="field"><label for="quick-to">To</label><select id="quick-to">%s</select></div>
    <button type="submit" class="secondary">Convert text</button>
  </form>
  <p class="big" id="result" role="status">–</p>
</main>
''' % tuple(["".join('<option value="%s"%s>%s</option>' % (u, ' selected' if u == sel else '', n) for u, n in [("mm", "millimetres"), ("cm", "centimetres"), ("m", "metres"), ("km", "kilometres"), ("in", "inches"), ("ft", "feet"), ("mi", "miles"), ("g", "grams"), ("kg", "kilograms"), ("oz", "ounces"), ("lb", "pounds")]) for sel in ("mi", "km", "mi")]),
 css=".big { font-size: 1.6rem; font-weight: 700; }",
 logic=[
  sec(1, 'use a switch: how many metres one unit is (mm 0.001, cm 0.01, m 1, km 1000, in 0.0254, ft 0.3048, mi 1609.344); 0 for unknown units', '''
// How many metres one of a length unit is. 0 means "not a length unit".
function metresPer(unit) {
  switch (unit) {
    case "mm": return 0.001;
    case "cm": return 0.01;
    case "m": return 1;
    case "km": return 1000;
    case "in": return 0.0254;
    case "ft": return 0.3048;
    case "mi": return 1609.344;
    default: return 0;
  }
}
''', ret="0"),
  sec(1, "use a switch: g 0.001, kg 1, oz 0.028349523125, lb 0.45359237; 0 for unknown units", '''
// How many kilograms one of a weight unit is. 0 means "not a weight unit".
function kilogramsPer(unit) {
  switch (unit) {
    case "g": return 0.001;
    case "kg": return 1;
    case "oz": return 0.028349523125;
    case "lb": return 0.45359237;
    default: return 0;
  }
}
''', ret="0"),
  sec(2, 'return "length" or "weight" using metresPer and kilogramsPer, or "" for unknown units', '''
// What a unit measures.
function category(unit) {
  if (metresPer(unit) > 0) return "length";
  if (kilogramsPer(unit) > 0) return "weight";
  return "";
}
''', ret='""'),
  sec(2, "if the categories differ or are unknown return NaN; otherwise convert to the base unit and then to the target", '''
// Converts value from one unit to another of the same category. NaN when that is impossible.
function convertUnits(value, from, to) {
  const kind = category(from);
  if (kind === "" || kind !== category(to)) return NaN;
  if (kind === "length") return value * metresPer(from) / metresPer(to);
  return value * kilogramsPer(from) / kilogramsPer(to);
}
''', ret="NaN"),
  sec(3, "round to 4 decimals with toFixed, then turn it back into a number and a string so trailing zeros disappear", '''
// Up to four decimals, without trailing zeros: 1.5 → "1.5", 1.60934 → "1.6093".
function formatNumber(n) {
  return String(Number(n.toFixed(4)));
}
''', ret='""'),
  sec(3, 'split the text at the first space with indexOf and slice; the number part must be a number and the unit known', '''
// Reads text such as "5 km" or "12.5 lb". Returns { ok: true, value, unit } or { ok: false, error }.
function parseQuantity(text) {
  const clean = text.trim();
  const space = clean.indexOf(" ");
  if (space === -1) return { ok: false, error: "Type a number, a space and a unit, for example 5 km." };
  const value = Number(clean.slice(0, space));
  const unit = clean.slice(space + 1).trim().toLowerCase();
  if (!Number.isFinite(value)) return { ok: false, error: "The first part must be a number." };
  if (category(unit) === "") return { ok: false, error: "Unknown unit: " + unit };
  return { ok: true, value, unit };
}
''', ret='{ ok: false, error: "Not written yet." }'),
 ],
 app=[sec(0, "", '''
const result = document.querySelector("#result");

function show(value, from, to) {
  const converted = convertUnits(value, from, to);
  result.textContent = Number.isNaN(converted) ? "These units measure different things." : value + " " + from + " = " + formatNumber(converted) + " " + to;
}

document.querySelector("#unit-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const value = Number(document.querySelector("#amount").value);
  if (!Number.isFinite(value) || document.querySelector("#amount").value.trim() === "") { result.textContent = "Enter a number."; return; }
  show(value, document.querySelector("#from").value, document.querySelector("#to").value);
});

document.querySelector("#quick-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const q = parseQuantity(document.querySelector("#quick").value);
  if (!q.ok) { result.textContent = q.error; return; }
  show(q.value, q.unit, document.querySelector("#quick-to").value);
});
''')],
 tests=[
  dict(stage=1, name="Metric length factors", kind="value", expr="[metresPer('mm'), metresPer('cm'), metresPer('m'), metresPer('km')]", expect=[0.001, 0.01, 1, 1000]),
  dict(stage=1, name="Imperial length factors", kind="value", expr="[metresPer('in'), metresPer('ft'), metresPer('mi')]", expect=[0.0254, 0.3048, 1609.344]),
  dict(stage=1, name="Weight factors", kind="value", expr="[kilogramsPer('g'), kilogramsPer('kg'), kilogramsPer('lb')]", expect=[0.001, 1, 0.45359237]),
  dict(stage=1, name="Unknown units are 0", kind="value", expr="[metresPer('kg'), kilogramsPer('km'), metresPer('')]", expect=[0, 0, 0]),
  dict(stage=2, name="Categories", kind="value", expr="[category('ft'), category('oz'), category('litre')]", expect=["length", "weight", ""]),
  dict(stage=2, name="1 mile in km", kind="value", expr="Math.round(convertUnits(1, 'mi', 'km') * 10000) / 10000", expect=1.6093),
  dict(stage=2, name="3 ft in cm", kind="value", expr="Math.round(convertUnits(3, 'ft', 'cm') * 100) / 100", expect=91.44),
  dict(stage=2, name="2.2 lb in kg", kind="value", expr="Math.round(convertUnits(2.2, 'lb', 'kg') * 1000) / 1000", expect=0.998),
  dict(stage=2, name="Length to weight is impossible", kind="value", expr="Number.isNaN(convertUnits(1, 'kg', 'km'))", expect=True),
  dict(stage=2, name="Unknown units are impossible", kind="value", expr="Number.isNaN(convertUnits(1, 'm', 'parsec'))", expect=True, hidden=True),
  dict(stage=3, name="Formatting removes trailing zeros", kind="value", expr="[formatNumber(1.5), formatNumber(1.609344), formatNumber(2), formatNumber(0.00001)]", expect=["1.5", "1.6093", "2", "0"]),
  dict(stage=3, name="Parsing '5 km'", kind="value", expr="parseQuantity('5 km')", expect={"ok": True, "value": 5, "unit": "km"}),
  dict(stage=3, name="Parsing ignores extra spaces and capitals", kind="value", expr="parseQuantity('  12.5   LB ')", expect={"ok": True, "value": 12.5, "unit": "lb"}),
  dict(stage=3, name="Parsing errors", kind="value", expr="[parseQuantity('5km').ok, parseQuantity('five km').error, parseQuantity('5 parsecs').error]", expect=[False, "The first part must be a number.", "Unknown unit: parsecs"]),
 ],
 ui=[
  dict(stage=3, name="Acceptance: 1 mi → km", kind="check", code="document.querySelector('#unit-form').requestSubmit(); return document.querySelector('#result').textContent === '1 mi = 1.6093 km'", expectText="'1 mi = 1.6093 km'"),
  dict(stage=3, name="Acceptance: 8 oz → g", kind="check", code="document.querySelector('#amount').value = '8'; document.querySelector('#from').value = 'oz'; document.querySelector('#to').value = 'g'; document.querySelector('#unit-form').requestSubmit(); return document.querySelector('#result').textContent === '8 oz = 226.7962 g'", expectText="'8 oz = 226.7962 g'"),
  dict(stage=3, name="Acceptance: kg → km is refused", kind="check", code="document.querySelector('#from').value = 'kg'; document.querySelector('#to').value = 'km'; document.querySelector('#unit-form').requestSubmit(); return document.querySelector('#result').textContent === 'These units measure different things.'", expectText="refusal message"),
  dict(stage=3, name="Acceptance: the quick box reads '5 km'", kind="check", code="document.querySelector('#quick-form').requestSubmit(); return document.querySelector('#result').textContent === '5 km = 3.1069 mi'", expectText="'5 km = 3.1069 mi'"),
 ],
 stages=[
  dict(n=1, slug="unit-factors", title="Unit factors", lessons=["lesson-008", "lesson-014", "lesson-021"], goal="Give every unit its factor to a base unit.", concepts=["switch", "numbers", "functions"],
       steps=["Discover the problem: plans use different units.", "Implement metresPer and kilogramsPer with switch statements.", "Run the tests: unknown units must return 0."]),
  dict(n=2, slug="convert-safely", title="Convert safely", lessons=["lesson-013", "lesson-025", "lesson-011"], goal="Convert through the base unit and refuse impossible conversions.", concepts=["combining functions", "comparisons", "NaN"],
       steps=["Implement category using the two factor functions.", "Implement convertUnits: base unit first, then the target.", "Return NaN when the categories differ.", "Press Run App and convert 1 mi to km."]),
  dict(n=3, slug="format-and-parse", title="Format and read text", lessons=["lesson-007", "lesson-010", "lesson-015"], goal="Show tidy numbers and read quantities typed as text.", concepts=["strings", "indexOf and slice", "type conversion", "acceptance tests"],
       steps=["Implement formatNumber with toFixed and Number.", "Implement parseQuantity with trim, indexOf, slice and toLowerCase.", "Run the logic tests and the acceptance tests.", "Try an extension challenge."]),
 ],
 troubleshooting=[("1 mi shows 1.6093440000000001.", "Use formatNumber to round to four decimals for display."), ("'5 KM' is unknown.", "Lower-case the unit with toLowerCase before checking it."), ("kg to km shows a number.", "Compare the categories of both units before converting.")],
 extensions=["Add volume units (ml, l, cup, gal) through litres.", "Add stones (14 lb) to the weight units.", "Show the reverse conversion under the result."],
 prompts=prompts("Unit Conversion Toolkit", "explain why converting through one base unit needs only one factor per unit.", "check my factors and my parseQuantity error cases.", "add volume units."),
 sampleData={"conversions.json": [{"text": "1 mi", "to": "km", "result": "1.6093"}, {"text": "8 oz", "to": "g", "result": "226.7962"}, {"text": "3 ft", "to": "cm", "result": "91.44"}]},
 demo="document.querySelector('#quick-form').requestSubmit();",
)

# ---------------------------------------------------------------- Project 6
P06 = dict(
 number=6, level=1, appTitle="Number Guessing Game", logicFile="game.js",
 logicIntro="game rules. Pure functions: no page access, so they can be tested.", appIntro=WIRING,
 summary="A guessing game with hints, a shrinking range, limited attempts and a score, built from small tested rule functions.",
 problem="A teacher wants a quick number game for a class: the computer picks a number from 1 to 100, players get seven attempts, each guess says higher or lower and how close it was, and a faster win earns more points. Invalid guesses must not cost an attempt.",
 scope=SCOPE,
 requirements=["Pick a secret whole number in a range (provided).", "Say whether a guess is too low, too high or correct.", "Give a closeness hint: Very close (within 3), Close (within 10) or Far.", "Narrow the shown range after each guess.", "Allow seven attempts; report won, lost or playing.", "Score (attempts left + 1) × 10 for a win.", "Reject guesses that are not whole numbers in the range without using an attempt."],
 userStories=["As a player, I want hints so I can find the number with strategy.", "As a player, I want my score to reward fewer guesses.", "As a developer, I want the rules tested with a known secret."],
 acceptance=["With secret 42, guessing 50 says 'Too high' and the range becomes 1–49.", "Guessing 42 says 'Correct!' and the game is won.", "Guessing 'abc' or 101 shows an error and does not use an attempt."],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Guess form, feedback, range, attempts and score."}, {"name": "Logic", "file": "game.js", "role": "Guess checks, hints, range, status and score. Your work."}, {"name": "Wiring", "file": "app.js", "role": "Holds the game state and updates the page. Provided."}],
 flow="Submit → parseGuess → error? show it : checkGuess → hint → narrowLow/narrowHigh → gameStatus → score → display",
 html='''
<main class="app">
  <h1>Number Guessing Game</h1>
  <p>I am thinking of a whole number from <strong id="low">1</strong> to <strong id="high">100</strong>.</p>
  <form id="guess-form" class="row" novalidate>
    <div class="field"><label for="guess">Your guess</label><input id="guess" inputmode="numeric" size="6" aria-describedby="guess-error"></div>
    <button type="submit">Guess</button>
    <button type="button" id="new-game" class="secondary">New game</button>
  </form>
  <p id="guess-error" class="error" aria-live="polite"></p>
  <p class="big" id="feedback" role="status">Make your first guess.</p>
  <p>Attempts left: <strong id="attempts">7</strong> · Score: <strong id="score">0</strong></p>
  <ol id="history" class="small"></ol>
</main>
''',
 css=".big { font-size: 1.4rem; font-weight: 700; }",
 logic=[
  sec(0, "", '''
// A random whole number from min to max (inclusive). Provided. rnd can be replaced in tests.
function randomInt(min, max, rnd = Math.random) {
  return min + Math.floor(rnd() * (max - min + 1));
}
'''),
  sec(1, 'return "Too low", "Too high" or "Correct!"', '''
// Compares a guess with the secret number.
function checkGuess(guess, secret) {
  if (guess < secret) return "Too low";
  if (guess > secret) return "Too high";
  return "Correct!";
}
''', ret='""'),
  sec(1, "accept only whole numbers from min to max; return { ok, value } or { ok: false, error }", '''
// Checks the text typed as a guess.
function parseGuess(text, min, max) {
  const value = Number(text);
  if (text.trim() === "" || !Number.isInteger(value)) return { ok: false, error: "Enter a whole number." };
  if (value < min || value > max) return { ok: false, error: "Guess a number from " + min + " to " + max + "." };
  return { ok: true, value };
}
''', ret="{ ok: true, value: Number(text) }"),
  sec(2, 'distance within 3 is "Very close", within 10 "Close", otherwise "Far"; "" when correct', '''
// How close a wrong guess was.
function hint(guess, secret) {
  const distance = Math.abs(guess - secret);
  if (distance === 0) return "";
  if (distance <= 3) return "Very close";
  if (distance <= 10) return "Close";
  return "Far";
}
''', ret='""'),
  sec(2, "after Too low the lowest possible number is guess + 1; otherwise it stays", '''
// The lowest number still possible after a guess and its result.
function narrowLow(low, guess, result) {
  return result === "Too low" ? Math.max(low, guess + 1) : low;
}
''', ret="low"),
  sec(2, "after Too high the highest possible number is guess − 1; otherwise it stays", '''
// The highest number still possible after a guess and its result.
function narrowHigh(high, guess, result) {
  return result === "Too high" ? Math.min(high, guess - 1) : high;
}
''', ret="high"),
  sec(3, 'return "won" after Correct!, "lost" when attempts are used up, otherwise "playing"', '''
// The state of the game after a guess.
function gameStatus(lastResult, attemptsUsed, maxAttempts) {
  if (lastResult === "Correct!") return "won";
  if (attemptsUsed >= maxAttempts) return "lost";
  return "playing";
}
''', ret='"playing"'),
  sec(3, "(attempts left + 1) × 10 for a win, 0 otherwise", '''
// Points for a game: fewer attempts score more.
function score(status, attemptsUsed, maxAttempts) {
  if (status !== "won") return 0;
  return (maxAttempts - attemptsUsed + 1) * 10;
}
''', ret="0"),
 ],
 app=[sec(0, "", '''
const MAX_ATTEMPTS = 7;
let secret, low, high, used, over;
const $ = (id) => document.querySelector("#" + id);

// Starts a game. Tests pass a known secret; players get a random one.
function startGame(knownSecret) {
  secret = knownSecret ?? randomInt(1, 100);
  low = 1; high = 100; used = 0; over = false;
  $("low").textContent = low; $("high").textContent = high;
  $("attempts").textContent = MAX_ATTEMPTS; $("score").textContent = 0;
  $("feedback").textContent = "Make your first guess."; $("history").innerHTML = ""; $("guess-error").textContent = "";
}

$("guess-form").addEventListener("submit", (event) => {
  event.preventDefault();
  if (over) { $("feedback").textContent = "The game is over. Press New game."; return; }
  const g = parseGuess($("guess").value, 1, 100);
  $("guess-error").textContent = g.ok ? "" : g.error;
  $("guess").setAttribute("aria-invalid", String(!g.ok));
  if (!g.ok) return;
  used++;
  const result = checkGuess(g.value, secret);
  low = narrowLow(low, g.value, result);
  high = narrowHigh(high, g.value, result);
  const status = gameStatus(result, used, MAX_ATTEMPTS);
  const h = hint(g.value, secret);
  $("feedback").textContent = status === "lost" ? "Out of attempts. The number was " + secret + "." : result + (h ? " · " + h : "");
  $("low").textContent = low; $("high").textContent = high;
  $("attempts").textContent = MAX_ATTEMPTS - used;
  $("score").textContent = score(status, used, MAX_ATTEMPTS);
  const li = document.createElement("li"); li.textContent = g.value + ": " + result; $("history").append(li);
  over = status !== "playing";
  $("guess").value = "";
});
$("new-game").addEventListener("click", () => startGame());
startGame();
''')],
 tests=[
  dict(stage=0 + 1, name="Guess comparisons", kind="value", expr="[checkGuess(30, 42), checkGuess(50, 42), checkGuess(42, 42)]", expect=["Too low", "Too high", "Correct!"]),
  dict(stage=1, name="Valid guesses", kind="value", expr="parseGuess(' 7 ', 1, 100)", expect={"ok": True, "value": 7}),
  dict(stage=1, name="Invalid guesses", kind="value", expr="[parseGuess('abc', 1, 100).error, parseGuess('4.5', 1, 100).error, parseGuess('101', 1, 100).error, parseGuess('', 1, 100).ok]", expect=["Enter a whole number.", "Enter a whole number.", "Guess a number from 1 to 100.", False]),
  dict(stage=1, name="The range limits are allowed", kind="value", expr="[parseGuess('1', 1, 100).ok, parseGuess('100', 1, 100).ok]", expect=[True, True], hidden=True),
  dict(stage=2, name="Hints by distance", kind="value", expr="[hint(45, 42), hint(39, 42), hint(52, 42), hint(53, 42), hint(42, 42)]", expect=["Very close", "Very close", "Close", "Far", ""]),
  dict(stage=2, name="The range narrows", kind="value", expr="[narrowLow(1, 30, 'Too low'), narrowHigh(100, 50, 'Too high'), narrowLow(31, 50, 'Too high'), narrowHigh(49, 30, 'Too low')]", expect=[31, 49, 31, 49]),
  dict(stage=2, name="A careless guess outside the range does not widen it", kind="value", expr="[narrowLow(40, 10, 'Too low'), narrowHigh(45, 90, 'Too high')]", expect=[40, 45], hidden=True),
  dict(stage=3, name="Game status", kind="value", expr="[gameStatus('Correct!', 7, 7), gameStatus('Too low', 7, 7), gameStatus('Too low', 3, 7)]", expect=["won", "lost", "playing"]),
  dict(stage=3, name="Scores reward fewer attempts", kind="value", expr="[score('won', 1, 7), score('won', 7, 7), score('lost', 7, 7)]", expect=[70, 10, 0]),
  dict(stage=3, name="randomInt stays in range at its extremes", kind="value", expr="[randomInt(1, 100, () => 0), randomInt(1, 100, () => 0.9999)]", expect=[1, 100]),
 ],
 ui=[
  dict(stage=3, name="Acceptance: with secret 42, guessing 50 says Too high and narrows the range", kind="check", code="startGame(42); document.querySelector('#guess').value = '50'; document.querySelector('#guess-form').requestSubmit(); return document.querySelector('#feedback').textContent === 'Too high · Close' && document.querySelector('#high').textContent === '49' && document.querySelector('#attempts').textContent === '6'", expectText="'Too high · Close', range up to 49, 6 attempts left"),
  dict(stage=3, name="Acceptance: an invalid guess does not use an attempt", kind="check", code="document.querySelector('#guess').value = '101'; document.querySelector('#guess-form').requestSubmit(); return document.querySelector('#guess-error').textContent === 'Guess a number from 1 to 100.' && document.querySelector('#attempts').textContent === '6'", expectText="error shown, still 6 attempts"),
  dict(stage=3, name="Acceptance: guessing 42 wins with a score", kind="check", code="document.querySelector('#guess').value = '42'; document.querySelector('#guess-form').requestSubmit(); return document.querySelector('#feedback').textContent === 'Correct!' && document.querySelector('#score').textContent === '60'", expectText="'Correct!' and score 60"),
 ],
 stages=[
  dict(n=1, slug="check-guesses", title="Check guesses", lessons=["lesson-011", "lesson-013", "lesson-010"], goal="Compare a guess with the secret and reject invalid guesses.", concepts=["comparisons", "if/else", "Number.isInteger"],
       steps=["Discover the problem: a fair game needs clear rules.", "Implement checkGuess.", "Implement parseGuess: whole numbers in the range only.", "Run the tests."]),
  dict(n=2, slug="hints-and-range", title="Hints and range", lessons=["lesson-012", "lesson-015", "lesson-022"], goal="Give closeness hints and narrow the possible range.", concepts=["Math.abs", "decision rules", "parameters"],
       steps=["Implement hint with Math.abs.", "Implement narrowLow and narrowHigh; never widen the range.", "Press Run App and play a round."]),
  dict(n=3, slug="status-and-score", title="Status and score", lessons=["lesson-014", "lesson-023", "lesson-025"], goal="Decide when the game ends and score a win.", concepts=["state", "return values", "acceptance tests"],
       steps=["Implement gameStatus and score.", "Run the logic tests, then the acceptance tests (they start a game with secret 42).", "Try an extension challenge."]),
 ],
 troubleshooting=[("An invalid guess used an attempt.", "app.js only counts a guess after parseGuess returns ok; check that parseGuess rejects it."), ("The range shows 1 to 101.", "narrowHigh must use guess − 1 and Math.min so the range never grows."), ("Every game is won with a score of 0.", "score needs the status string 'won' from gameStatus.")],
 extensions=["Add difficulty levels with ranges of 1–50, 1–100 and 1–1000.", "Keep the best score for the session.", "Warn when a guess is outside the narrowed range and do not count it."],
 prompts=prompts("Number Guessing Game", "explain how passing a known secret makes a random game testable.", "check my parseGuess and narrowing rules for edge cases.", "add difficulty levels."),
 sampleData={"games.json": [{"secret": 42, "guesses": [50, 30, 40, 42], "results": ["Too high", "Too low", "Too low", "Correct!"], "score": 40}]},
 demo="for (const g of ['50', '25']) { document.querySelector('#guess').value = g; document.querySelector('#guess-form').requestSubmit(); }",
)
