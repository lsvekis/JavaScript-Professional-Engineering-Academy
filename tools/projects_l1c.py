"""Level 1 projects 7, 8 and 10 (Level 1 capstone)."""
from project_kit import sec, prompts
from projects_l1b import SCOPE, WIRING, field

# ---------------------------------------------------------------- Project 7
P07 = dict(
 number=7, level=1, appTitle="Password Strength Explorer", logicFile="password.js",
 logicIntro="password rules. Pure functions: no page access, so they can be tested. Nothing you type leaves the page.",
 appIntro=WIRING,
 summary="Score a password as you type: character checks with loops, a strength label, a common-password check and specific advice.",
 problem="People choose weak passwords because nobody tells them why a password is weak. This explorer checks length, character variety and a list of very common passwords, then gives a label and concrete advice. It runs only in the page: nothing is stored or sent.",
 scope=SCOPE,
 requirements=["Check for lower-case letters, capitals, digits and symbols by looping over the characters.", "Score 1 point for 8+ characters, 1 more for 12+, and 1 for each kind of character (0–6).", "Label scores 0–2 Weak, 3–4 Fair, 5 Strong and 6 Very strong.", "Treat a password from the common list as Weak with a score of 0, whatever it contains.", "Give advice for everything that is missing.", "Update while typing; never store or send the password."],
 userStories=["As a user, I want to see why my password is weak.", "As a user, I want advice I can act on straight away.", "As a developer, I want the scoring rules tested."],
 acceptance=["'sunflower' scores 2 and is Weak, with advice to add capitals, digits and symbols.", "'Sunflower-42-Garden' scores 6: Very strong.", "'Password1' is not on the list but 'password' is: it scores 0."],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Password field, show/hide button, meter, label and advice."}, {"name": "Logic", "file": "password.js", "role": "Character checks, score, label, common list and advice. Your work."}, {"name": "Wiring", "file": "app.js", "role": "Updates the meter on every input event. Provided."}],
 flow="input event → assess(password) → { score, label, advice } → meter, label and advice",
 html='''
<main class="app">
  <h1>Password Strength Explorer</h1>
  <p class="muted small">Everything happens in this page: the password is not stored or sent anywhere. Do not type a real password you use.</p>
  <div class="field"><label for="pw">Password to test</label>
    <div class="row"><input id="pw" type="password" autocomplete="off" spellcheck="false" aria-describedby="label advice"><button type="button" id="toggle" class="secondary" aria-pressed="false">Show</button></div>
  </div>
  <meter id="meter" min="0" max="6" low="3" high="5" optimum="6" value="0" aria-label="Strength score"></meter>
  <p class="big" id="label" aria-live="polite">Type a password</p>
  <p id="advice" aria-live="polite"></p>
</main>
''',
 css="meter { width: 100%; height: 22px; }\n.big { font-size: 1.3rem; font-weight: 700; }",
 logic=[
  sec(0, "", '''
// Very common passwords (a short teaching list). Provided.
const COMMON = "password,123456,123456789,qwerty,letmein,welcome,admin,iloveyou,monkey,dragon,football,abc123";
'''),
  sec(1, "loop over the characters; return true when one is from a to z", '''
// True when the text contains a lower-case letter a–z.
function hasLower(text) {
  for (const ch of text) {
    if (ch >= "a" && ch <= "z") return true;
  }
  return false;
}
''', ret="false"),
  sec(1, "loop over the characters; return true when one is from A to Z", '''
// True when the text contains a capital letter A–Z.
function hasUpper(text) {
  for (const ch of text) {
    if (ch >= "A" && ch <= "Z") return true;
  }
  return false;
}
''', ret="false"),
  sec(1, "loop over the characters; return true when one is from 0 to 9", '''
// True when the text contains a digit 0–9.
function hasDigit(text) {
  for (const ch of text) {
    if (ch >= "0" && ch <= "9") return true;
  }
  return false;
}
''', ret="false"),
  sec(1, "true when a character is not a letter, not a digit and not a space", '''
// True when the text contains a symbol: anything that is not a letter, a digit or a space.
function hasSymbol(text) {
  for (const ch of text) {
    const letterOrDigit = (ch >= "a" && ch <= "z") || (ch >= "A" && ch <= "Z") || (ch >= "0" && ch <= "9");
    if (!letterOrDigit && ch !== " ") return true;
  }
  return false;
}
''', ret="false"),
  sec(2, "1 point for 8+ characters, 1 more for 12+, and 1 for each kind of character", '''
// A score from 0 to 6.
function scorePassword(text) {
  let points = 0;
  if (text.length >= 8) points++;
  if (text.length >= 12) points++;
  if (hasLower(text)) points++;
  if (hasUpper(text)) points++;
  if (hasDigit(text)) points++;
  if (hasSymbol(text)) points++;
  return points;
}
''', ret="0"),
  sec(2, "0–2 Weak, 3–4 Fair, 5 Strong, 6 Very strong", '''
// A label for a score.
function strengthLabel(points) {
  if (points <= 2) return "Weak";
  if (points <= 4) return "Fair";
  if (points === 5) return "Strong";
  return "Very strong";
}
''', ret='""'),
  sec(3, 'compare in lower case; search ","+COMMON+"," for ","+text+"," so only whole entries match', '''
// True when the password is on the common list (ignoring capitals).
function isCommon(text) {
  if (text === "") return false;
  return ("," + COMMON + ",").includes("," + text.toLowerCase() + ",");
}
''', ret="false"),
  sec(3, "build one sentence per missing rule, separated by spaces; \"Looks good.\" when nothing is missing", '''
// Advice for everything that is missing.
function advice(text) {
  if (isCommon(text)) return "This password is on a list of very common passwords. Choose something else.";
  let tips = "";
  if (text.length < 12) tips += "Use at least 12 characters. ";
  if (!hasUpper(text)) tips += "Add a capital letter. ";
  if (!hasDigit(text)) tips += "Add a digit. ";
  if (!hasSymbol(text)) tips += "Add a symbol such as - or !. ";
  return tips === "" ? "Looks good." : tips.trim();
}
''', ret='""'),
  sec(3, "score 0 and Weak for common passwords; otherwise use scorePassword and strengthLabel; include advice", '''
// Everything the page shows: { score, label, advice }.
function assess(text) {
  const score = isCommon(text) ? 0 : scorePassword(text);
  return { score, label: strengthLabel(score), advice: advice(text) };
}
''', ret='{ score: scorePassword(text), label: strengthLabel(scorePassword(text)), advice: "" }'),
 ],
 app=[sec(0, "", '''
const input = document.querySelector("#pw");
const toggle = document.querySelector("#toggle");

function update() {
  if (input.value === "") {
    document.querySelector("#meter").value = 0;
    document.querySelector("#label").textContent = "Type a password";
    document.querySelector("#advice").textContent = "";
    return;
  }
  const result = assess(input.value);
  document.querySelector("#meter").value = result.score;
  document.querySelector("#label").textContent = result.label + " (" + result.score + " of 6)";
  document.querySelector("#advice").textContent = result.advice;
}

input.addEventListener("input", update);
toggle.addEventListener("click", () => {
  const show = input.type === "password";
  input.type = show ? "text" : "password";
  toggle.textContent = show ? "Hide" : "Show";
  toggle.setAttribute("aria-pressed", String(show));
});
''')],
 tests=[
  dict(stage=1, name="Lower-case letters", kind="value", expr="[hasLower('abc'), hasLower('ABC1')]", expect=[True, False]),
  dict(stage=1, name="Capitals", kind="value", expr="[hasUpper('abC'), hasUpper('abc')]", expect=[True, False]),
  dict(stage=1, name="Digits", kind="value", expr="[hasDigit('a1'), hasDigit('abc')]", expect=[True, False]),
  dict(stage=1, name="Symbols, but not spaces", kind="value", expr="[hasSymbol('a-b'), hasSymbol('a b'), hasSymbol('Ab1')]", expect=[True, False, False]),
  dict(stage=1, name="An empty password has nothing", kind="value", expr="[hasLower(''), hasUpper(''), hasDigit(''), hasSymbol('')]", expect=[False, False, False, False], hidden=True),
  dict(stage=2, name="Scores", kind="value", expr="[scorePassword('sunflower'), scorePassword('Sunflower42'), scorePassword('Sunflower-42-Garden'), scorePassword('')]", expect=[2, 4, 6, 0]),
  dict(stage=2, name="Length boundaries", kind="value", expr="[scorePassword('abcdefg'), scorePassword('abcdefgh'), scorePassword('abcdefghijk'), scorePassword('abcdefghijkl')]", expect=[1, 2, 2, 3]),
  dict(stage=2, name="Labels", kind="value", expr="[0, 2, 3, 4, 5, 6].map(strengthLabel)", expect=["Weak", "Weak", "Fair", "Fair", "Strong", "Very strong"]),
  dict(stage=3, name="Common passwords match whole entries, ignoring capitals", kind="value", expr="[isCommon('password'), isCommon('PassWord'), isCommon('Password1'), isCommon('pass'), isCommon('')]", expect=[True, True, False, False, False]),
  dict(stage=3, name="Advice lists what is missing", kind="value", expr="advice('sunflower')", expect="Use at least 12 characters. Add a capital letter. Add a digit. Add a symbol such as - or !."),
  dict(stage=3, name="Advice for a strong password", kind="value", expr="advice('Sunflower-42-Garden')", expect="Looks good."),
  dict(stage=3, name="assess puts it together; common passwords score 0", kind="value", expr="[assess('qwerty').score, assess('qwerty').label, assess('Sunflower-42-Garden').label]", expect=[0, "Weak", "Very strong"]),
 ],
 ui=[
  dict(stage=3, name="Acceptance: typing updates the label and meter", kind="check", code="const i = document.querySelector('#pw'); i.value = 'Sunflower-42-Garden'; i.dispatchEvent(new Event('input')); return document.querySelector('#label').textContent === 'Very strong (6 of 6)' && document.querySelector('#meter').value === 6", expectText="'Very strong (6 of 6)', meter 6"),
  dict(stage=3, name="Acceptance: a common password is Weak with advice", kind="check", code="const i = document.querySelector('#pw'); i.value = 'password'; i.dispatchEvent(new Event('input')); return document.querySelector('#label').textContent === 'Weak (0 of 6)' && document.querySelector('#advice').textContent.startsWith('This password is on a list')", expectText="'Weak (0 of 6)' and common-list advice"),
  dict(stage=3, name="Acceptance: Show reveals the password and is announced as pressed", kind="check", code="document.querySelector('#toggle').click(); return document.querySelector('#pw').type === 'text' && document.querySelector('#toggle').getAttribute('aria-pressed') === 'true'", expectText="type=text, aria-pressed=true"),
 ],
 stages=[
  dict(n=1, slug="character-checks", title="Character checks", lessons=["lesson-007", "lesson-016", "lesson-018"], goal="Loop over the characters to find lower-case letters, capitals, digits and symbols.", concepts=["for...of loops", "string comparison", "early return"],
       steps=["Discover the problem: why is a password weak?", "Implement hasLower, hasUpper and hasDigit with a loop and an early return.", "Implement hasSymbol: anything that is not a letter, digit or space.", "Run the tests."]),
  dict(n=2, slug="score-and-label", title="Score and label", lessons=["lesson-012", "lesson-013", "lesson-025"], goal="Combine the checks into a score and a label.", concepts=["counters", "if chains", "combining functions"],
       steps=["Implement scorePassword by counting points.", "Implement strengthLabel; test every boundary.", "Press Run App and type a few passwords."]),
  dict(n=3, slug="common-list-and-advice", title="Common list and advice", lessons=["lesson-007", "lesson-015", "lesson-020"], goal="Catch common passwords and explain what is missing.", concepts=["includes", "building strings", "acceptance tests"],
       steps=["Implement isCommon with the comma trick so 'pass' does not match 'password'.", "Implement advice and assess.", "Run the logic and acceptance tests.", "Try an extension challenge."]),
 ],
 troubleshooting=[("'pass' is reported as common.", "Search for ',pass,' in ',' + COMMON + ',' so only whole entries match."), ("Spaces count as symbols.", "Exclude the space character in hasSymbol."), ("The label never changes.", "app.js listens for input events; check assess returns an object with score, label and advice.")],
 extensions=["Penalise three identical characters in a row (aaa), with tests.", "Show a checklist with a tick for each rule.", "Estimate the number of possible passwords for the character kinds used."],
 prompts=prompts("Password Strength Explorer", "explain how comparing characters such as ch >= \"a\" && ch <= \"z\" works.", "check my scoring rules and the common-list matching.", "penalise repeated characters."),
 sampleData={"passwords.json": [{"password": "sunflower", "score": 2, "label": "Weak"}, {"password": "Sunflower42", "score": 4, "label": "Fair"}, {"password": "Sunflower-42-Garden", "score": 6, "label": "Very strong"}, {"password": "qwerty", "score": 0, "label": "Weak"}]},
 demo="const i = document.querySelector('#pw'); i.value = 'Sunflower42'; i.dispatchEvent(new Event('input'));",
)

# ---------------------------------------------------------------- Project 8
QUIZ_DATA = '''
// questions.js · the quiz questions (fictional practice set). Provided: you will build data like this in Level 2.
const QUESTIONS = [
  { text: "Which keyword declares a variable that cannot be reassigned?", options: ["let", "const", "var", "static"], answer: 1 },
  { text: "What does typeof 42 return?", options: ["\\"number\\"", "\\"integer\\"", "\\"digit\\"", "\\"float\\""], answer: 0 },
  { text: "Which operator checks equality without type conversion?", options: ["=", "==", "===", "=>"], answer: 2 },
  { text: "How many times does for (let i = 0; i < 3; i++) run its body?", options: ["2", "3", "4", "Forever"], answer: 1 },
  { text: "What does a function return when it has no return statement?", options: ["0", "null", "\\"\\"", "undefined"], answer: 3 },
];
'''
P08 = dict(
 number=8, level=1, appTitle="Interactive Quiz Game", logicFile="quiz.js", dataFile="questions.js", data=QUIZ_DATA,
 logicIntro="quiz rules. Pure functions: no page access, so they can be tested.", appIntro=WIRING,
 summary="A five-question JavaScript quiz with streak bonuses, progress, a final percentage and a message, built from tested rule functions.",
 problem="A study group wants a short quiz to check what they learned this week. Each correct answer scores 10 points plus a bonus for an answer streak, the quiz shows progress, and the end screen gives a percentage and an encouraging message.",
 scope=SCOPE,
 requirements=["Check an answer by comparing the chosen option with the correct one.", "Score 10 points per correct answer plus 2 points for each previous correct answer in the streak (bonus up to 10).", "Show 'Question 2 of 5' progress.", "Work out the percentage of the maximum score and a message for it.", "Move to the next question and end after the last one.", "Track the current and best streak."],
 userStories=["As a learner, I want instant feedback on each answer.", "As a learner, I want a final score and a message.", "As a developer, I want the scoring rules tested."],
 acceptance=["Answering the first question correctly scores 10 and shows Correct!.", "Two correct answers in a row score 10 + 12 = 22.", "Five correct answers score 10 + 12 + 14 + 16 + 18 = 70, which is 100% and Outstanding!."],
 layers=[{"name": "Data", "file": "questions.js", "role": "The questions, options and answers. Provided."}, {"name": "Logic", "file": "quiz.js", "role": "Answer checks, points, streaks, progress and results. Your work."}, {"name": "Wiring", "file": "app.js", "role": "Shows a question, handles option clicks and the end screen. Provided."}],
 flow="Click option → isCorrect → pointsFor(streak) → streakAfter → nextIndex → render question or results (percentScore, resultMessage)",
 html='''
<main class="app">
  <h1>Interactive Quiz Game</h1>
  <p id="progress" class="muted">–</p>
  <section id="question-box" aria-live="polite">
    <h2 id="question">–</h2>
    <div id="options" class="options" role="group" aria-labelledby="question"></div>
  </section>
  <p id="feedback" role="status"></p>
  <p>Score: <strong id="score">0</strong> · Streak: <strong id="streak">0</strong> · Best streak: <strong id="best">0</strong></p>
  <div class="row"><button type="button" id="next" hidden>Next question</button><button type="button" id="restart" class="secondary" hidden>Play again</button></div>
  <section id="results" hidden><h2>Results</h2><p class="big" id="final"></p><p id="message"></p></section>
</main>
''',
 css=".options { display: grid; gap: 8px; }\n.options button { text-align: left; background: #e7ebf3; color: #1b1f2a; }\n.options button.right { background: #cdebd6; } .options button.wrong { background: #f6d5d2; }\n.big { font-size: 1.6rem; font-weight: 700; }",
 logic=[
  sec(1, "true when the chosen option index equals the answer index", '''
// True when the chosen option is the correct one.
function isCorrect(choice, answer) {
  return choice === answer;
}
''', ret="false"),
  sec(1, "0 for a wrong answer; otherwise 10 plus 2 × the streak so far, with the bonus capped at 10", '''
// Points for an answer. streak = correct answers in a row before this one.
function pointsFor(correct, streak) {
  if (!correct) return 0;
  return 10 + Math.min(streak * 2, 10);
}
''', ret="0"),
  sec(1, "the streak grows by 1 after a correct answer and goes back to 0 after a wrong one", '''
// The streak after an answer.
function streakAfter(streak, correct) {
  return correct ? streak + 1 : 0;
}
''', ret="0"),
  sec(2, 'return "Question n of total", counting from 1', '''
// Progress text for a question index (0-based).
function progressText(index, total) {
  return "Question " + (index + 1) + " of " + total;
}
''', ret='""'),
  sec(2, "the best of the two streaks", '''
// The best streak so far.
function bestStreak(best, streak) {
  return Math.max(best, streak);
}
''', ret="0"),
  sec(2, "index + 1, or -1 when there are no more questions", '''
// The next question index, or -1 at the end of the quiz.
function nextIndex(index, total) {
  return index + 1 < total ? index + 1 : -1;
}
''', ret="-1"),
  sec(3, "the highest score possible: add pointsFor(true, streak) for every question with a loop", '''
// The highest score possible for a number of questions (every answer correct).
function maxScore(total) {
  let sum = 0;
  for (let i = 0; i < total; i++) sum += pointsFor(true, i);
  return sum;
}
''', ret="0"),
  sec(3, "score ÷ max × 100, rounded to a whole number; 0 when max is 0", '''
// Percentage of the maximum score.
function percentScore(score, max) {
  if (max <= 0) return 0;
  return Math.round(score / max * 100);
}
''', ret="0"),
  sec(3, '90+ "Outstanding!", 70+ "Great job!", 50+ "Good effort.", otherwise "Keep practising."', '''
// A message for a final percentage.
function resultMessage(percent) {
  if (percent >= 90) return "Outstanding!";
  if (percent >= 70) return "Great job!";
  if (percent >= 50) return "Good effort.";
  return "Keep practising.";
}
''', ret='""'),
 ],
 app=[sec(0, "", '''
let index = 0, score = 0, streak = 0, best = 0, answered = false;
const $ = (id) => document.querySelector("#" + id);

function renderQuestion() {
  const q = QUESTIONS[index];
  answered = false;
  $("progress").textContent = progressText(index, QUESTIONS.length);
  $("question").textContent = q.text;
  $("options").innerHTML = "";
  q.options.forEach((text, i) => {
    const b = document.createElement("button");
    b.type = "button"; b.textContent = text; b.dataset.choice = i;
    $("options").append(b);
  });
  $("feedback").textContent = ""; $("next").hidden = true;
  $("question-box").hidden = false; $("results").hidden = true; $("restart").hidden = true;
}

$("options").addEventListener("click", (event) => {
  const b = event.target.closest("button");
  if (!b || answered) return;
  answered = true;
  const q = QUESTIONS[index], choice = Number(b.dataset.choice);
  const correct = isCorrect(choice, q.answer);
  score += pointsFor(correct, streak);
  streak = streakAfter(streak, correct);
  best = bestStreak(best, streak);
  b.classList.add(correct ? "right" : "wrong");
  $("options").children[q.answer].classList.add("right");
  $("feedback").textContent = correct ? "Correct!" : "Not quite. The answer is " + q.options[q.answer] + ".";
  $("score").textContent = score; $("streak").textContent = streak; $("best").textContent = best;
  $("next").textContent = nextIndex(index, QUESTIONS.length) === -1 ? "See results" : "Next question";
  $("next").hidden = false; $("next").focus();
});

$("next").addEventListener("click", () => {
  const n = nextIndex(index, QUESTIONS.length);
  if (n !== -1) { index = n; renderQuestion(); return; }
  const percent = percentScore(score, maxScore(QUESTIONS.length));
  $("question-box").hidden = true; $("next").hidden = true; $("results").hidden = false; $("restart").hidden = false;
  $("final").textContent = score + " points (" + percent + "%)";
  $("message").textContent = resultMessage(percent);
});

$("restart").addEventListener("click", () => {
  index = 0; score = 0; streak = 0;
  $("score").textContent = 0; $("streak").textContent = 0;
  renderQuestion();
});

renderQuestion();
''')],
 tests=[
  dict(stage=1, name="Correct and wrong choices", kind="value", expr="[isCorrect(1, 1), isCorrect(0, 1)]", expect=[True, False]),
  dict(stage=1, name="Points with a streak bonus", kind="value", expr="[pointsFor(true, 0), pointsFor(true, 1), pointsFor(true, 4), pointsFor(false, 3)]", expect=[10, 12, 18, 0]),
  dict(stage=1, name="The bonus is capped at 10", kind="value", expr="[pointsFor(true, 5), pointsFor(true, 9)]", expect=[20, 20]),
  dict(stage=1, name="Streaks grow and reset", kind="value", expr="[streakAfter(2, true), streakAfter(2, false)]", expect=[3, 0]),
  dict(stage=2, name="Progress counts from 1", kind="value", expr="progressText(1, 5)", expect="Question 2 of 5"),
  dict(stage=2, name="Best streak", kind="value", expr="[bestStreak(3, 1), bestStreak(1, 4)]", expect=[3, 4]),
  dict(stage=2, name="Next index and the end", kind="value", expr="[nextIndex(0, 5), nextIndex(3, 5), nextIndex(4, 5)]", expect=[1, 4, -1]),
  dict(stage=3, name="Maximum score for five questions", kind="value", expr="maxScore(5)", expect=70),
  dict(stage=3, name="Maximum score uses the bonus cap", kind="value", expr="maxScore(8)", expect=10 + 12 + 14 + 16 + 18 + 20 + 20 + 20, hidden=True),
  dict(stage=3, name="Percentages", kind="value", expr="[percentScore(70, 70), percentScore(22, 70), percentScore(0, 0)]", expect=[100, 31, 0]),
  dict(stage=3, name="Messages at the boundaries", kind="value", expr="[90, 89, 70, 50, 49].map(resultMessage)", expect=["Outstanding!", "Great job!", "Great job!", "Good effort.", "Keep practising."]),
  dict(stage=3, name="The question data is valid", kind="value", expr="QUESTIONS.every((q) => q.answer >= 0 && q.answer < q.options.length)", expect=True),
 ],
 ui=[
  dict(stage=3, name="Acceptance: a correct first answer scores 10", kind="check", code="document.querySelector('[data-choice=\"1\"]').click(); return document.querySelector('#feedback').textContent === 'Correct!' && document.querySelector('#score').textContent === '10' && document.querySelector('#progress').textContent === 'Question 1 of 5'", expectText="'Correct!', score 10"),
  dict(stage=3, name="Acceptance: a second correct answer scores 12 more", kind="check", code="document.querySelector('#next').click(); document.querySelector('[data-choice=\"0\"]').click(); return document.querySelector('#score').textContent === '22' && document.querySelector('#streak').textContent === '2'", expectText="score 22, streak 2"),
  dict(stage=3, name="Acceptance: all correct ends with 100% and Outstanding!", kind="check", code="for (const c of [2, 1, 3]) { document.querySelector('#next').click(); document.querySelector('[data-choice=\"' + c + '\"]').click(); } document.querySelector('#next').click(); return document.querySelector('#final').textContent === '70 points (100%)' && document.querySelector('#message').textContent === 'Outstanding!'", expectText="'70 points (100%)', 'Outstanding!'"),
 ],
 stages=[
  dict(n=1, slug="answers-and-points", title="Answers and points", lessons=["lesson-011", "lesson-022", "lesson-023"], goal="Check answers and score them with a streak bonus.", concepts=["comparison", "Math.min", "parameters"],
       steps=["Discover the problem: a quiz that rewards consistency.", "Look at questions.js: each question stores the index of its answer.", "Implement isCorrect, pointsFor and streakAfter.", "Run the tests."]),
  dict(n=2, slug="progress", title="Progress", lessons=["lesson-007", "lesson-013", "lesson-021"], goal="Show progress, track the best streak and move through the questions.", concepts=["template text", "Math.max", "end conditions"],
       steps=["Implement progressText, bestStreak and nextIndex.", "Press Run App and answer a few questions.", "Check what happens after the last question."]),
  dict(n=3, slug="results", title="Results", lessons=["lesson-016", "lesson-015", "lesson-025"], goal="Score the whole quiz and give a message.", concepts=["for loops", "percentages", "decision rules", "acceptance tests"],
       steps=["Implement maxScore with a loop that reuses pointsFor.", "Implement percentScore and resultMessage.", "Run the logic and acceptance tests.", "Try an extension challenge."]),
 ],
 troubleshooting=[("The score jumps by 20 on the first answer.", "The bonus uses the streak before the answer: call pointsFor before streakAfter."), ("The quiz never ends.", "nextIndex must return -1 after the last question."), ("100% is never reached.", "maxScore must add the same bonus the player can earn, so reuse pointsFor.")],
 extensions=["Add five questions to questions.js and check the data test still passes.", "Shuffle the order of the options and keep the answer correct.", "Show a review of wrong answers on the results screen."],
 prompts=prompts("Interactive Quiz Game", "explain why the streak bonus must use the streak from before the answer.", "check my scoring and end-of-quiz rules.", "shuffle the options without breaking the answers."),
 sampleData={"answers.json": [{"choices": [1, 0, 2, 1, 3], "score": 70, "percent": 100}, {"choices": [1, 1, 2, 1, 3], "score": 10 + 0 + 10 + 12 + 14, "percent": 66}]},
 demo="document.querySelector('[data-choice=\"1\"]').click();",
)

# ---------------------------------------------------------------- Project 10 (Level 1 capstone)
P10 = dict(
 number=10, level=1, appTitle="Personal Finance Toolkit", logicFile="finance.js",
 logicIntro="finance logic. Pure functions: no page access, so they can be tested. Results are estimates for learning, not financial advice.",
 appIntro=WIRING,
 summary="The Level 1 capstone: savings growth with compound interest, loan payments, debt payoff time and a payment schedule, built in four tested stages.",
 problem="Someone planning their finances wants three answers in one place: how savings grow with interest, what a loan costs each month, and how long it takes to pay off a balance with a fixed payment. The toolkit must refuse impossible input and must never loop forever when a payment is too small. All results are estimates for learning, not financial advice.",
 scope=SCOPE + " This capstone combines everything from Level 1: arithmetic, conditions, loops and functions.",
 requirements=["Calculate simple interest and a compound balance (interest added a number of times per year).", "Calculate a fixed monthly loan payment and the total interest paid.", "Count the months to pay off a balance with a fixed payment, and detect payments too small to ever finish.", "Count the months to reach a savings goal with monthly deposits and interest.", "Print the first months of a loan schedule.", "Reject empty, non-numeric or negative amounts and rates above 100%."],
 userStories=["As a saver, I want to see what $5,000 becomes in 10 years at 4%.", "As a borrower, I want the monthly payment for a $20,000 loan over 60 months.", "As someone with a card balance, I want to know how long $150 a month takes, or that it never finishes."],
 acceptance=["$5,000 at 4% compounded monthly for 10 years grows to $7,454.16.", "$20,000 at 6% over 60 months costs $386.66 a month and $3,199.60 of interest.", "A $3,000 balance at 19.99% with $150 a month takes 25 months.", "A $3,000 balance at 19.99% with $40 a month shows 'The payment does not cover the interest.'"],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Three calculators: savings, loan and payoff, with a schedule."}, {"name": "Logic", "file": "finance.js", "role": "Interest, payments, payoff and savings loops, schedule and validation. Your work."}, {"name": "Wiring", "file": "app.js", "role": "Reads each form, validates it and shows the results. Provided."}],
 flow="Submit → parseNumber for each field → compoundBalance | monthlyPayment + totalInterest + scheduleText | monthsToPayOff → formatMoney → display",
 html='''
<main class="app">
  <h1>Personal Finance Toolkit</h1>
  <p class="small muted">Estimates for learning only, not financial advice.</p>
  <section aria-labelledby="h-save"><h2 id="h-save">Savings growth</h2>
    <form id="save-form" class="row" novalidate>
      %s %s %s
      <button type="submit">Grow</button>
    </form>
    <p id="save-result" role="status">–</p>
  </section>
  <section aria-labelledby="h-loan"><h2 id="h-loan">Loan payment</h2>
    <form id="loan-form" class="row" novalidate>
      %s %s %s
      <button type="submit">Calculate</button>
    </form>
    <p id="loan-result" role="status">–</p>
    <pre id="schedule"></pre>
  </section>
  <section aria-labelledby="h-pay"><h2 id="h-pay">Pay off a balance</h2>
    <form id="pay-form" class="row" novalidate>
      %s %s %s
      <button type="submit">How long?</button>
    </form>
    <p id="pay-result" role="status">–</p>
  </section>
</main>
''' % (field("s-amount", "Starting amount", "5000"), field("s-rate", "Rate %", "4"), field("s-years", "Years", "10"),
       field("l-amount", "Loan amount", "20000"), field("l-rate", "Rate %", "6"), field("l-months", "Months", "60"),
       field("p-balance", "Balance", "3000"), field("p-rate", "Rate %", "19.99"), field("p-payment", "Monthly payment", "150")),
 css="section { border-top: 1px solid #dde2ea; margin-top: 12px; }\n.row .field { width: 140px; }\npre { background: #f4f6fa; padding: 10px; border-radius: 8px; white-space: pre-wrap; }",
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
  sec(1, "principal × rate ÷ 100 × years, rounded", '''
// Simple interest: interest on the principal only.
function simpleInterest(principal, ratePercent, years) {
  return roundMoney(principal * ratePercent / 100 * years);
}
''', ret="0"),
  sec(1, "loop years × timesPerYear times, adding balance × rate ÷ 100 ÷ timesPerYear each time; round at the end", '''
// Balance after compounding: interest is added timesPerYear times a year.
function compoundBalance(principal, ratePercent, years, timesPerYear) {
  let balance = principal;
  const periods = years * timesPerYear;
  for (let i = 0; i < periods; i++) {
    balance += balance * ratePercent / 100 / timesPerYear;
  }
  return roundMoney(balance);
}
''', ret="principal"),
  sec(2, "r = rate ÷ 12 ÷ 100; payment = principal × r ÷ (1 − (1 + r) ** −months); principal ÷ months when r is 0; round", '''
// Fixed monthly payment for a loan (standard amortisation formula).
function monthlyPayment(principal, annualRatePercent, months) {
  const r = annualRatePercent / 12 / 100;
  if (r === 0) return roundMoney(principal / months);
  return roundMoney(principal * r / (1 - (1 + r) ** -months));
}
''', ret="0"),
  sec(2, "payment × months − principal, rounded", '''
// Total interest paid over the loan.
function totalInterest(payment, months, principal) {
  return roundMoney(payment * months - principal);
}
''', ret="0"),
  sec(3, "each month add interest then subtract the payment; return -1 if the payment does not cover the first month's interest; stop after 1200 months", '''
// Months to pay off a balance with a fixed payment. -1 when the payment never pays it off.
function monthsToPayOff(balance, annualRatePercent, payment) {
  const r = annualRatePercent / 12 / 100;
  if (payment <= balance * r) return -1;
  let months = 0;
  while (balance > 0 && months < 1200) {
    balance = balance + balance * r - payment;
    months++;
  }
  return balance > 0 ? -1 : months;
}
''', ret="-1"),
  sec(3, "each month add interest then the deposit; count months until the goal is reached; -1 if the deposit is 0 or less", '''
// Months of deposits (with monthly interest) to reach a savings goal.
function monthsToSave(goal, deposit, annualRatePercent) {
  if (deposit <= 0) return -1;
  const r = annualRatePercent / 12 / 100;
  let saved = 0, months = 0;
  while (saved < goal && months < 1200) {
    saved = saved + saved * r + deposit;
    months++;
  }
  return months;
}
''', ret="-1"),
  sec(4, "reject empty text, non-numbers, negatives and values above max", '''
// Checks a number typed in a field. Returns { ok: true, value } or { ok: false, error }.
function parseNumber(text, max) {
  const value = Number(text);
  if (text.trim() === "" || !Number.isFinite(value)) return { ok: false, error: "Enter a number." };
  if (value < 0) return { ok: false, error: "Enter 0 or more." };
  if (value > max) return { ok: false, error: "Enter " + max + " or less." };
  return { ok: true, value };
}
''', ret="{ ok: true, value: Number(text) }"),
  sec(4, 'one line per month for the first rows months: "Month 1: interest $100.00, principal $286.66, balance $19,713.34", joined with "\\n"', '''
// The first rows of a loan schedule as text.
function scheduleText(principal, annualRatePercent, months, rows) {
  const r = annualRatePercent / 12 / 100;
  const payment = monthlyPayment(principal, annualRatePercent, months);
  let balance = principal, text = "";
  for (let m = 1; m <= Math.min(rows, months); m++) {
    const interest = roundMoney(balance * r);
    const toPrincipal = roundMoney(payment - interest);
    balance = roundMoney(balance - toPrincipal);
    if (text !== "") text += "\\n";
    text += "Month " + m + ": interest " + formatMoney(interest) + ", principal " + formatMoney(toPrincipal) + ", balance " + formatMoney(balance);
  }
  return text;
}
''', ret='""'),
 ],
 app=[sec(0, "", '''
const $ = (id) => document.querySelector("#" + id);

// Reads and validates fields; returns the values or null after showing the errors.
function read(fields) {
  const values = {};
  let ok = true;
  for (const [id, max] of fields) {
    const r = parseNumber($(id).value, max);
    $(id + "-error").textContent = r.ok ? "" : r.error;
    $(id).setAttribute("aria-invalid", String(!r.ok));
    if (r.ok) values[id] = r.value; else ok = false;
  }
  return ok ? values : null;
}

$("save-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const v = read([["s-amount", 1e9], ["s-rate", 100], ["s-years", 100]]);
  if (!v) return;
  const balance = compoundBalance(v["s-amount"], v["s-rate"], v["s-years"], 12);
  $("save-result").textContent = formatMoney(v["s-amount"]) + " grows to " + formatMoney(balance) + " (simple interest would give " + formatMoney(v["s-amount"] + simpleInterest(v["s-amount"], v["s-rate"], v["s-years"])) + ")";
});

$("loan-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const v = read([["l-amount", 1e9], ["l-rate", 100], ["l-months", 600]]);
  if (!v || v["l-months"] < 1) return;
  const pay = monthlyPayment(v["l-amount"], v["l-rate"], v["l-months"]);
  $("loan-result").textContent = formatMoney(pay) + " a month · " + formatMoney(totalInterest(pay, v["l-months"], v["l-amount"])) + " of interest in total";
  $("schedule").textContent = scheduleText(v["l-amount"], v["l-rate"], v["l-months"], 3);
});

$("pay-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const v = read([["p-balance", 1e9], ["p-rate", 100], ["p-payment", 1e9]]);
  if (!v) return;
  const months = monthsToPayOff(v["p-balance"], v["p-rate"], v["p-payment"]);
  $("pay-result").textContent = months === -1 ? "The payment does not cover the interest." : months + " months (" + Math.floor(months / 12) + " years and " + (months % 12) + (months % 12 === 1 ? " month)" : " months)");
});
''')],
 tests=[
  dict(stage=1, name="Simple interest", kind="value", expr="simpleInterest(5000, 4, 10)", expect=2000),
  dict(stage=1, name="Compound interest, monthly", kind="value", expr="compoundBalance(5000, 4, 10, 12)", expect=7454.16),
  dict(stage=1, name="Compound interest, yearly", kind="value", expr="compoundBalance(1000, 10, 2, 1)", expect=1210),
  dict(stage=1, name="Zero years leaves the principal", kind="value", expr="compoundBalance(1000, 5, 0, 12)", expect=1000, hidden=True),
  dict(stage=2, name="Monthly payment", kind="value", expr="monthlyPayment(20000, 6, 60)", expect=386.66),
  dict(stage=2, name="A 0% loan divides evenly", kind="value", expr="monthlyPayment(1200, 0, 12)", expect=100),
  dict(stage=2, name="Total interest", kind="value", expr="totalInterest(386.66, 60, 20000)", expect=3199.6),
  dict(stage=3, name="Months to pay off a card balance", kind="value", expr="monthsToPayOff(3000, 19.99, 150)", expect=25),
  dict(stage=3, name="A payment that does not cover the interest never finishes", kind="value", expr="[monthsToPayOff(3000, 19.99, 40), monthsToPayOff(3000, 19.99, 0)]", expect=[-1, -1]),
  dict(stage=3, name="A 0% balance", kind="value", expr="monthsToPayOff(1000, 0, 250)", expect=4),
  dict(stage=3, name="Months to save with interest", kind="value", expr="[monthsToSave(1000, 250, 0), monthsToSave(1000, 0, 5), monthsToSave(6000, 500, 6)]", expect=[4, -1, 12]),
  dict(stage=4, name="Valid numbers", kind="value", expr="parseNumber('19.99', 100)", expect={"ok": True, "value": 19.99}),
  dict(stage=4, name="Invalid numbers", kind="value", expr="[parseNumber('', 100).error, parseNumber('abc', 100).error, parseNumber('-1', 100).error, parseNumber('101', 100).error]", expect=["Enter a number.", "Enter a number.", "Enter 0 or more.", "Enter 100 or less."]),
  dict(stage=4, name="Schedule, first two months", kind="value", expr="scheduleText(20000, 6, 60, 2)", expect="Month 1: interest $100.00, principal $286.66, balance $19,713.34\nMonth 2: interest $98.57, principal $288.09, balance $19,425.25"),
  dict(stage=4, name="The schedule never has more rows than months", kind="value", expr="scheduleText(1200, 0, 2, 5).split('\\n').length", expect=2, hidden=True),
 ],
 ui=[
  dict(stage=4, name="Acceptance: savings growth", kind="check", code="document.querySelector('#save-form').requestSubmit(); return document.querySelector('#save-result').textContent.startsWith('$5,000.00 grows to $7,454.16')", expectText="'$5,000.00 grows to $7,454.16'"),
  dict(stage=4, name="Acceptance: loan payment and schedule", kind="check", code="document.querySelector('#loan-form').requestSubmit(); return document.querySelector('#loan-result').textContent === '$386.66 a month · $3,199.60 of interest in total' && document.querySelector('#schedule').textContent.split('\\n').length === 3", expectText="'$386.66 a month · $3,199.60 …' and 3 schedule lines"),
  dict(stage=4, name="Acceptance: payoff time and a payment that is too small", kind="check", code="const f = document.querySelector('#pay-form'); f.requestSubmit(); const a = document.querySelector('#pay-result').textContent; document.querySelector('#p-payment').value = '40'; f.requestSubmit(); return a === '25 months (2 years and 1 month)' && document.querySelector('#pay-result').textContent === 'The payment does not cover the interest.'", expectText="'25 months …' then the warning"),
  dict(stage=4, name="Acceptance: a rate above 100% is rejected", kind="check", code="document.querySelector('#s-rate').value = '120'; document.querySelector('#save-form').requestSubmit(); return document.querySelector('#s-rate-error').textContent === 'Enter 100 or less.'", expectText="#s-rate-error 'Enter 100 or less.'"),
 ],
 stages=[
  dict(n=1, slug="interest", title="Interest", lessons=["lesson-008", "lesson-016", "lesson-023"], goal="Calculate simple interest and a compound balance with a loop.", concepts=["arithmetic", "for loops", "accumulators"],
       steps=["Discover the problem: three money questions, one toolkit.", "Implement simpleInterest.", "Implement compoundBalance with a for loop; round only at the end.", "Run the tests."]),
  dict(n=2, slug="loan-payment", title="Loan payment", lessons=["lesson-008", "lesson-013", "lesson-022"], goal="Calculate a monthly payment and the total interest.", concepts=["exponents", "special cases", "parameters"],
       steps=["Implement monthlyPayment with the formula; handle a 0% rate separately.", "Implement totalInterest.", "Press Run App and try the loan calculator."]),
  dict(n=3, slug="payoff-and-goals", title="Payoff and goals", lessons=["lesson-017", "lesson-018", "lesson-020"], goal="Count months with loops that are guaranteed to stop.", concepts=["while loops", "guard conditions", "loop limits"],
       steps=["Implement monthsToPayOff: detect payments that never finish before looping.", "Implement monthsToSave.", "Run the tests, including the too-small payment."]),
  dict(n=4, slug="validate-and-schedule", title="Validate and schedule", lessons=["lesson-010", "lesson-019", "lesson-025"], goal="Validate every field and print a payment schedule.", concepts=["validation", "building text in a loop", "acceptance tests"],
       steps=["Implement parseNumber with a maximum.", "Implement scheduleText, rounding each line's values.", "Run the logic tests and the acceptance tests.", "Complete the capstone with an extension challenge and document it in the README."]),
 ],
 troubleshooting=[("The page freezes on How long?", "monthsToPayOff loops forever when the payment does not cover the interest. Check before the loop and keep the 1200-month limit."), ("The balance is off by a cent.", "Round once at the end in compoundBalance, but round each schedule line's values before using them."), ("monthlyPayment is NaN for 0%.", "With r = 0 the formula divides by 0; return principal ÷ months instead.")],
 extensions=["Add an extra one-off payment to the payoff calculator.", "Compare paying $150 and $200 a month side by side.", "Show the full schedule in a table instead of three text lines."],
 prompts=prompts("Personal Finance Toolkit (Level 1 capstone)", "explain the loan payment formula with a small example, without giving me the code.", "check my loops for any input that could make them run forever.", "add an extra one-off payment."),
 sampleData={"finance.json": [{"calculator": "savings", "amount": 5000, "rate": 4, "years": 10, "result": 7454.16}, {"calculator": "loan", "amount": 20000, "rate": 6, "months": 60, "payment": 386.66, "interest": 3199.6}, {"calculator": "payoff", "balance": 3000, "rate": 19.99, "payment": 150, "months": 25}]},
 demo="document.querySelector('#save-form').requestSubmit(); document.querySelector('#loan-form').requestSubmit(); document.querySelector('#pay-form').requestSubmit();",
)
