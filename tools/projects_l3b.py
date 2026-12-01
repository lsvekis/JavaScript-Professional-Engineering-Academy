"""Level 3 projects 26–30 (30 is the Level 3 capstone). Same shape as projects_l3a: pure state
functions in the logic file, rendering and events in app.js. Built with project_kit."""
from project_kit import sec, prompts
from projects_l3a import SCOPE

# ---------------------------------------------------------------- Project 26
P26 = dict(
 number=26, level=3, appTitle="Flashcard Learning Application", logicFile="flashcards.js",
 logicIntro="flashcard state. Pure functions for the study order, Leitner boxes and session scores.",
 appIntro="shows one card at a time, flips it, records answers and handles the add form. You write this file.",
 summary="A flashcard trainer that uses Leitner boxes: cards you know move to a higher box, cards you miss go back to box 1, and the weakest cards come first. Works fully from the keyboard.",
 problem="Reading notes again is a slow way to learn. Flashcards with spaced repetition are faster: you test yourself, and the cards you get wrong come back sooner. The app needs a clear front/back flip, keyboard shortcuts, a score for the session and cards that keep their box between visits.",
 scope=SCOPE,
 requirements=["Each card has id, front, back and box (1 to 3).", "Study cards in box order (lowest first), then by id.", "Flip with a button that reports its state with aria-pressed; show the answer buttons only after flipping.", "A right answer moves the card up one box (at most 3); a wrong one sends it back to box 1.", "Show progress ('Card 2 of 4'), the cards per box and the session score.", "Keyboard: F flips, Y marks right, N marks wrong (ignored while typing in the form).", "Add new cards (both sides required) and save every change."],
 userStories=["As a learner, I want the cards I keep missing to come first.", "As a learner, I want to study without touching the mouse.", "As a learner, I want my progress kept for next time."],
 acceptance=["The session starts on 'What does const prevent?' with 'Card 1 of 4'.", "Flipping shows the back and the answer buttons.", "After 3 right and 1 wrong the session shows 'Session complete' and '3 of 4 right (75%)'.", "An empty side is refused with 'Enter both sides of the card.'"],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Card, flip and answer buttons, stats, add form."}, {"name": "State", "file": "flashcards.js", "role": "Study order, boxes, scores, adding cards. Your work."}, {"name": "View and events", "file": "app.js", "role": "showCard, answers, keyboard, storage. Your work."}],
 flow="Flip → flipped = !flipped → showCard() · Answer → cards = answerCard(cards, id, correct) → save → next card → showCard() + renderStats()",
 html='''
<main class="app">
  <h1>Flashcards</h1>
  <section id="study" aria-label="Study">
    <p id="progress" class="muted"></p>
    <p id="card-face" class="card-face" aria-live="polite"></p>
    <div class="row">
      <button type="button" id="flip" aria-pressed="false">Flip card</button>
      <span id="answers" class="row" hidden>
        <button type="button" id="right">I knew it (Y)</button>
        <button type="button" id="wrong" class="secondary">Not yet (N)</button>
      </span>
      <button type="button" id="restart" class="secondary">Restart</button>
    </div>
    <p class="small muted">Keys: F flips, Y marks right, N marks wrong.</p>
  </section>
  <h2>Progress</h2>
  <p id="boxes"></p>
  <p id="score" role="status"></p>
  <h2>Add a card</h2>
  <form id="add-form" novalidate>
    <div class="field"><label for="front">Front (question)</label><input id="front" autocomplete="off"></div>
    <div class="field"><label for="back">Back (answer)</label><input id="back" autocomplete="off"></div>
    <p id="add-error" class="error" role="alert"></p>
    <button type="submit">Add card</button>
  </form>
</main>
''',
 css=".card-face { min-height: 4.5em; display: grid; place-items: center; text-align: center; font-size: 1.2rem; border: 2px solid #dde2ea; border-radius: 12px; padding: 16px; margin: 8px 0; background: #fff; }\n[aria-pressed=\"true\"] { background: #1f7a3a; }",
 logic=[
  sec(0, "", '''
// Sample cards (fictional study set). box 1 = still learning, box 3 = known well.
const SAMPLE_CARDS = [
  { id: 1, front: "What does const prevent?", back: "Reassigning the variable", box: 1 },
  { id: 2, front: "Which method adds to the end of an array?", back: "push", box: 2 },
  { id: 3, front: "What does JSON.stringify return?", back: "A string", box: 1 },
  { id: 4, front: "Which event fires when a form is sent?", back: "submit", box: 3 },
];
const MAX_BOX = 3;
'''),
  sec(1, "a sorted copy: lower box first, then lower id", '''
// The order to study the cards in (a copy; the original is not changed).
function studyOrder(cards) {
  return [...cards].sort((a, b) => a.box - b.box || a.id - b.id);
}
''', ret="cards"),
  sec(1, '"Card n of total" for index n-1, or "Finished" once index reaches total', '''
// Progress text for the current position.
function progressLabel(index, total) {
  return index >= total ? "Finished" : "Card " + (index + 1) + " of " + total;
}
''', ret='""'),
  sec(2, "map to a copy; right → box + 1 (at most MAX_BOX), wrong → box 1", '''
// Records an answer by moving the card between boxes.
function answerCard(cards, id, correct) {
  return cards.map((c) => (c.id === id ? { ...c, box: correct ? Math.min(c.box + 1, MAX_BOX) : 1 } : c));
}
''', ret="cards"),
  sec(2, "an array [cards in box 1, box 2, box 3]", '''
// How many cards are in each box.
function boxCounts(cards) {
  const counts = [0, 0, 0];
  for (const c of cards) counts[c.box - 1]++;
  return counts;
}
''', ret="[0, 0, 0]"),
  sec(2, "results is an array of true/false; return { answered, correct, percent } with percent rounded (0 when nothing answered)", '''
// Score for the session so far.
function sessionStats(results) {
  const correct = results.filter(Boolean).length;
  const percent = results.length ? Math.round((correct / results.length) * 100) : 0;
  return { answered: results.length, correct, percent };
}
''', ret="{ answered: 0, correct: 0, percent: 0 }"),
  sec(3, "trim both sides; if either is empty return { ok: false, error }; otherwise { ok: true, cards } with the new card in box 1", '''
// Adds a card. Returns { ok: true, cards } or { ok: false, error }.
function addCard(cards, front, back) {
  const f = front.trim();
  const b = back.trim();
  if (f === "" || b === "") return { ok: false, error: "Enter both sides of the card." };
  const id = cards.reduce((max, c) => Math.max(max, c.id), 0) + 1;
  return { ok: true, cards: [...cards, { id, front: f, back: b, box: 1 }] };
}
''', ret='{ ok: false, error: "Not written yet." }'),
 ],
 app=[
  sec(0, "", '''
const STORAGE_KEY = "jspa-flashcards";
const $ = (id) => document.querySelector("#" + id);
let order = [];   // card ids for this session
let index = 0;    // position in order
let flipped = false;
let results = []; // true / false per answer

function startSession() {
  order = studyOrder(cards).map((c) => c.id);
  index = 0;
  flipped = false;
  results = [];
  showCard();
  renderStats();
}
'''),
  sec(1, "show the current card's front (or back when flipped), the progress, the flip button's aria-pressed and the answer buttons; when the session is over show 'Session complete' and disable Flip", '''
// Draws the current card.
function showCard() {
  const card = cards.find((c) => c.id === order[index]);
  $("progress").textContent = progressLabel(index, order.length);
  $("flip").disabled = !card;
  $("flip").setAttribute("aria-pressed", String(flipped));
  $("answers").hidden = !card || !flipped;
  if (!card) {
    $("card-face").textContent = order.length ? "Session complete. Press Restart to study again." : "No cards yet. Add one below.";
    return;
  }
  $("card-face").textContent = flipped ? card.back : card.front;
}
'''),
  sec(1, "a click on #flip toggles flipped and calls showCard()", '''
// Connects the flip button.
function bindCard() {
  $("flip").addEventListener("click", () => {
    flipped = !flipped;
    showCard();
  });
}
'''),
  sec(2, "update cards with answerCard, push the result, save, move to the next card unflipped, then showCard() and renderStats()", '''
// Records an answer for the current card and moves on.
function answer(correct) {
  const id = order[index];
  if (id === undefined || !flipped) return;
  cards = answerCard(cards, id, correct);
  results.push(correct);
  saveCards(cards);
  index++;
  flipped = false;
  showCard();
  renderStats();
}
'''),
  sec(2, "#boxes shows 'Box 1: n, Box 2: n, Box 3: n'; #score shows 'c of a right (p%)' or 'No answers yet.'", '''
// Draws the box counts and the score.
function renderStats() {
  const [b1, b2, b3] = boxCounts(cards);
  $("boxes").textContent = "Box 1: " + b1 + ", Box 2: " + b2 + ", Box 3: " + b3;
  const s = sessionStats(results);
  $("score").textContent = s.answered ? s.correct + " of " + s.answered + " right (" + s.percent + "%)" : "No answers yet.";
}
'''),
  sec(2, "clicks on #right and #wrong call answer(); a keydown listener on document handles f, y and n, but not while typing in an input", '''
// Connects the answer buttons and the keyboard shortcuts.
function bindAnswers() {
  $("right").addEventListener("click", () => answer(true));
  $("wrong").addEventListener("click", () => answer(false));
  document.addEventListener("keydown", (event) => {
    if (event.target.closest && event.target.closest("input, textarea")) return;
    const key = event.key.toLowerCase();
    if (key === "f" && !$("flip").disabled) {
      flipped = !flipped;
      showCard();
    } else if (key === "y") {
      answer(true);
    } else if (key === "n") {
      answer(false);
    }
  });
}
'''),
  sec(3, "submit: addCard; on error show it and set aria-invalid; on success clear the form, save and startSession(). #restart calls startSession()", '''
// Connects the add form and the restart button.
function bindAddForm() {
  $("add-form").addEventListener("submit", (event) => {
    event.preventDefault();
    const r = addCard(cards, $("front").value, $("back").value);
    $("add-error").textContent = r.ok ? "" : r.error;
    $("front").setAttribute("aria-invalid", String(!r.ok && $("front").value.trim() === ""));
    $("back").setAttribute("aria-invalid", String(!r.ok && $("back").value.trim() === ""));
    if (!r.ok) return;
    cards = r.cards;
    $("front").value = "";
    $("back").value = "";
    saveCards(cards);
    startSession();
  });
  $("restart").addEventListener("click", startSession);
}
'''),
  sec(3, "localStorage.setItem(STORAGE_KEY, JSON.stringify(list))", '''
// Saves the cards (with their boxes).
function saveCards(list) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(list));
}
'''),
  sec(3, "parse inside try/catch; accept only an array of cards with a front, a back and a box from 1 to 3; otherwise SAMPLE_CARDS", '''
// Loads the cards, or the samples when nothing valid is saved.
function loadCards() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY));
    const valid = Array.isArray(saved) && saved.length > 0 && saved.every((c) => typeof c.front === "string" && typeof c.back === "string" && c.box >= 1 && c.box <= MAX_BOX);
    return valid ? saved : SAMPLE_CARDS;
  } catch (e) {
    return SAMPLE_CARDS;
  }
}
''', ret="SAMPLE_CARDS"),
  sec(0, "", '''
let cards = loadCards();
bindCard();
bindAnswers();
bindAddForm();
startSession();
'''),
 ],
 tests=[
  dict(stage=1, name="Study order: lowest box first", kind="value", expr="[studyOrder(SAMPLE_CARDS).map((c) => c.id), SAMPLE_CARDS[1].id]", expect=[[1, 3, 2, 4], 2]),
  dict(stage=1, name="Progress text", kind="value", expr="[progressLabel(0, 4), progressLabel(3, 4), progressLabel(4, 4)]", expect=["Card 1 of 4", "Card 4 of 4", "Finished"]),
  dict(stage=2, name="Right answers move up, wrong answers go back to box 1", kind="value", expr="[answerCard(SAMPLE_CARDS, 2, true)[1].box, answerCard(SAMPLE_CARDS, 4, true)[3].box, answerCard(SAMPLE_CARDS, 2, false)[1].box, SAMPLE_CARDS[1].box]", expect=[3, 3, 1, 2]),
  dict(stage=2, name="Cards per box", kind="value", expr="[boxCounts(SAMPLE_CARDS), boxCounts([])]", expect=[[2, 1, 1], [0, 0, 0]]),
  dict(stage=2, name="Session score", kind="value", expr="[sessionStats([true, false, true]), sessionStats([])]", expect=[{"answered": 3, "correct": 2, "percent": 67}, {"answered": 0, "correct": 0, "percent": 0}]),
  dict(stage=3, name="Adding a card", kind="value", expr="(() => { const r = addCard(SAMPLE_CARDS, ' What is NaN? ', ' Not a Number '); return [r.ok, r.cards.at(-1), SAMPLE_CARDS.length]; })()", expect=[True, {"id": 5, "front": "What is NaN?", "back": "Not a Number", "box": 1}, 4]),
  dict(stage=3, name="Both sides are required", kind="value", expr="[addCard(SAMPLE_CARDS, '', 'x').error, addCard(SAMPLE_CARDS, 'x', '  ').ok]", expect=["Enter both sides of the card.", False]),
 ],
 ui=[
  dict(stage=1, name="The first card shows its front", kind="check", code="return document.querySelector('#card-face').textContent === 'What does const prevent?' && document.querySelector('#progress').textContent === 'Card 1 of 4' && document.querySelector('#flip').getAttribute('aria-pressed') === 'false' && document.querySelector('#answers').hidden", expectText="front, 'Card 1 of 4', not pressed"),
  dict(stage=1, name="Flipping shows the back", kind="check", code="document.querySelector('#flip').click(); return document.querySelector('#card-face').textContent === 'Reassigning the variable' && document.querySelector('#flip').getAttribute('aria-pressed') === 'true' && !document.querySelector('#answers').hidden", expectText="back, aria-pressed true, answer buttons shown"),
  dict(stage=2, name="A right answer moves on", kind="check", code="document.querySelector('#right').click(); return document.querySelector('#progress').textContent === 'Card 2 of 4' && document.querySelector('#card-face').textContent === 'What does JSON.stringify return?' && document.querySelector('#boxes').textContent === 'Box 1: 1, Box 2: 2, Box 3: 1' && document.querySelector('#score').textContent === '1 of 1 right (100%)'", expectText="'Card 2 of 4', boxes 1/2/1, 100%"),
  dict(stage=2, name="Keyboard: F flips, N marks wrong", kind="check", code="const key = (k) => document.body.dispatchEvent(new KeyboardEvent('keydown', { key: k, bubbles: true })); key('f'); const back = document.querySelector('#card-face').textContent; key('n'); return back === 'A string' && document.querySelector('#progress').textContent === 'Card 3 of 4' && document.querySelector('#score').textContent === '1 of 2 right (50%)'", expectText="'A string', then 'Card 3 of 4', 50%"),
  dict(stage=2, name="Finishing the session", kind="check", code="for (let i = 0; i < 2; i++) { document.querySelector('#flip').click(); document.querySelector('#right').click(); } return document.querySelector('#progress').textContent === 'Finished' && document.querySelector('#card-face').textContent.startsWith('Session complete') && document.querySelector('#flip').disabled && document.querySelector('#score').textContent === '3 of 4 right (75%)' && document.querySelector('#boxes').textContent === 'Box 1: 1, Box 2: 1, Box 3: 2'", expectText="'Finished', 75%, boxes 1/1/2"),
  dict(stage=3, name="Boxes are saved", kind="check", code="const saved = JSON.parse(localStorage.getItem('jspa-flashcards')); return Array.isArray(saved) && saved.length === 4 && saved.find((c) => c.id === 1).box === 2", expectText="jspa-flashcards holds 4 cards, card 1 in box 2"),
  dict(stage=3, name="Adding a card restarts the session", kind="check", code="document.querySelector('#front').value = ' What is NaN? '; document.querySelector('#back').value = 'Not a Number'; document.querySelector('#add-form').requestSubmit(); return document.querySelector('#add-error').textContent === '' && JSON.parse(localStorage.getItem('jspa-flashcards')).length === 5 && document.querySelector('#progress').textContent === 'Card 1 of 5' && document.querySelector('#card-face').textContent === 'What does JSON.stringify return?' && document.querySelector('#front').value === ''", expectText="5 cards, 'Card 1 of 5'"),
  dict(stage=3, name="An empty side is refused", kind="check", code="document.querySelector('#front').value = ''; document.querySelector('#back').value = 'x'; document.querySelector('#add-form').requestSubmit(); return document.querySelector('#add-error').textContent === 'Enter both sides of the card.' && document.querySelector('#front').getAttribute('aria-invalid') === 'true'", expectText="error shown, front aria-invalid"),
  dict(stage=3, name="Restart puts the weakest card first", kind="check", code="document.querySelector('#flip').click(); document.querySelector('#right').click(); document.querySelector('#restart').click(); return document.querySelector('#progress').textContent === 'Card 1 of 5' && document.querySelector('#card-face').textContent === 'What is NaN?' && document.querySelector('#score').textContent === 'No answers yet.'", expectText="'What is NaN?' first, score reset"),
  dict(stage=3, name="Broken saved data falls back to the samples", kind="check", code="localStorage.setItem('jspa-flashcards', '[1,'); const ok = loadCards() === SAMPLE_CARDS; localStorage.removeItem('jspa-flashcards'); return ok", expectText="SAMPLE_CARDS"),
 ],
 stages=[
  dict(n=1, slug="show-and-flip", title="Show and flip a card", lessons=["lesson-066", "lesson-053", "lesson-060"], goal="Pick the study order and show one card that flips.", concepts=["sorting by two keys", "rendering from state", "aria-pressed toggle buttons"],
       steps=["Discover the problem: weak cards should come first.", "Implement studyOrder and progressLabel in flashcards.js.", "Implement showCard and bindCard in app.js.", "Run the tests, then press Run App and flip the card."]),
  dict(n=2, slug="answers-and-keyboard", title="Answers, boxes and the keyboard", lessons=["lesson-056", "lesson-057", "lesson-073"], goal="Record answers, move cards between boxes and add keyboard shortcuts.", concepts=["Leitner boxes", "immutable updates", "keydown events", "ignoring keys while typing"],
       steps=["Implement answerCard, boxCounts and sessionStats.", "Implement answer, renderStats and bindAnswers.", "Study a whole session with only the keyboard.", "Run the tests."]),
  dict(n=3, slug="add-and-save", title="Add cards and save progress", lessons=["lesson-064", "lesson-068", "lesson-069"], goal="Add your own cards and keep every box between visits.", concepts=["custom validation", "aria-invalid", "localStorage", "validating saved data"],
       steps=["Implement addCard.", "Implement bindAddForm, saveCards and loadCards.", "Run all the tests.", "Download the project and add cards for something you are learning."]),
 ],
 troubleshooting=[("Pressing N while typing a card marks an answer.", "Return early from the keydown listener when event.target is inside an input."), ("The same card keeps coming back.", "Increase index after each answer; the order is fixed at the start of a session."), ("A card shows undefined.", "order holds ids. Find the card with cards.find((c) => c.id === order[index]).")],
 extensions=["Add a fourth box and only show box 3 cards every other session.", "Shuffle cards that share a box.", "Edit or delete a card."],
 prompts=prompts("Flashcard Learning Application", "explain how the Leitner box system decides the study order.", "check my keyboard handling for keys that fire while typing.", "add a shuffle that keeps the box order."),
 sampleData={"cards.json": [{"id": 1, "front": "What does const prevent?", "back": "Reassigning the variable", "box": 1}]},
 demo="document.querySelector('#flip').click();",
)

# ---------------------------------------------------------------- Project 27
P27 = dict(
 number=27, level=3, appTitle="Habit Tracking Application", logicFile="habits.js",
 logicIntro="habit state. Dates are 'YYYY-MM-DD' strings and today is passed in, so the tests always give the same answer.",
 appIntro="draws the 7-day grid and handles ticking, deleting and adding habits. You write this file.",
 summary="A habit tracker with a 7-day grid of toggle buttons, streaks, completion rates and a daily summary, saved in localStorage.",
 problem="Habits stick when you can see your progress. The tracker shows the last seven days for each habit, lets you tick a day on or off, counts the current streak (which is still alive if today is not ticked yet) and the share of days done.",
 scope=SCOPE,
 requirements=["Each habit has id, name and days (a sorted array of 'YYYY-MM-DD' dates).", "Show a grid of the last 7 days ending TODAY; each cell is a toggle button with aria-pressed and a label such as 'Drink water on 2026-03-10'.", "Streak: consecutive days ending today, or ending yesterday when today is not ticked yet.", "Completion rate: the percentage of the last 7 days that are ticked, rounded.", "Summary: 'n of m habits done today'.", "Add habits (no empty names, no duplicates ignoring capitals), delete habits, and save every change."],
 userStories=["As a user, I want to tick today with one click.", "As a user, I want to see how long my streak is.", "As a user, I want a missed day to reset the streak."],
 acceptance=["Drink water starts with a 4 day streak and 57%.", "Ticking Read 20 pages today gives it a 3 day streak.", "Unticking yesterday for Drink water drops its streak to 1 day.", "Adding 'walk' when 'Walk' exists shows 'You already track that habit.'"],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Grid table, summary, add form."}, {"name": "State", "file": "habits.js", "role": "Dates, toggling, streaks, rates, adding. Your work."}, {"name": "View and events", "file": "app.js", "role": "renderGrid, summary, events, storage. Your work."}],
 flow="Click a day → habits = toggleDay(habits, id, day) → save → renderGrid() + renderSummary()",
 html='''
<main class="app wide">
  <h1>Habit Tracker</h1>
  <p class="muted">Today is <span id="today"></span>.</p>
  <div class="table-wrap"><table id="grid"><thead></thead><tbody></tbody></table></div>
  <p id="summary" role="status"></p>
  <h2>Add a habit</h2>
  <form id="habit-form" class="row" novalidate>
    <div class="field" style="flex:1"><label for="habit-name">Habit</label><input id="habit-name" autocomplete="off" aria-describedby="habit-error"></div>
    <button type="submit">Add habit</button>
  </form>
  <p id="habit-error" class="error" role="alert"></p>
</main>
''',
 css=".app.wide { max-width: 860px; }\n.table-wrap { overflow-x: auto; }\n#grid td button { min-width: 2.2em; padding: 4px 6px; background: #e7ebf3; color: #1b1f2a; }\n#grid td button[aria-pressed=\"true\"] { background: #1f7a3a; color: #fff; }\n#grid th, #grid td { text-align: center; }\n#grid th:first-child, #grid td:first-child { text-align: left; }",
 logic=[
  sec(0, "", '''
// "Today" is fixed so the examples and tests never change. A real app would use the current date.
const TODAY = "2026-03-10";
const SAMPLE_HABITS = [
  { id: 1, name: "Drink water", days: ["2026-03-07", "2026-03-08", "2026-03-09", "2026-03-10"] },
  { id: 2, name: "Read 20 pages", days: ["2026-03-04", "2026-03-08", "2026-03-09"] },
  { id: 3, name: "Stretch", days: ["2026-03-05"] },
];

// Adds n days to a "YYYY-MM-DD" date. UTC avoids daylight-saving surprises.
function addDays(iso, n) {
  const d = new Date(iso + "T00:00:00Z");
  d.setUTCDate(d.getUTCDate() + n);
  return d.toISOString().slice(0, 10);
}
'''),
  sec(1, "an array of n dates ending with today, oldest first (use addDays)", '''
// The last n days, oldest first.
function lastDays(today, n) {
  const days = [];
  for (let i = n - 1; i >= 0; i--) days.push(addDays(today, -i));
  return days;
}
''', ret="[]"),
  sec(1, "true when the habit's days include day", '''
// Was the habit done on this day?
function isDone(habit, day) {
  return habit.days.includes(day);
}
''', ret="false"),
  sec(2, "map to a copy; for the habit with this id remove the day if present, otherwise add it and sort", '''
// Ticks or unticks one day.
function toggleDay(habits, id, day) {
  return habits.map((h) => {
    if (h.id !== id) return h;
    const days = h.days.includes(day) ? h.days.filter((d) => d !== day) : [...h.days, day].sort();
    return { ...h, days };
  });
}
''', ret="habits"),
  sec(2, "count back day by day from today (or from yesterday when today is not done) while isDone is true", '''
// Current streak in days.
function streak(habit, today) {
  let day = isDone(habit, today) ? today : addDays(today, -1);
  let count = 0;
  while (isDone(habit, day)) {
    count++;
    day = addDays(day, -1);
  }
  return count;
}
''', ret="0"),
  sec(2, "the rounded percentage of lastDays(today, n) that are done", '''
// Share of the last n days that are done, as a whole percentage.
function completionRate(habit, today, n) {
  const done = lastDays(today, n).filter((day) => isDone(habit, day)).length;
  return Math.round((done / n) * 100);
}
''', ret="0"),
  sec(2, "how many habits are done today", '''
// Number of habits ticked today.
function doneToday(habits, today) {
  return habits.filter((h) => isDone(h, today)).length;
}
''', ret="0"),
  sec(3, "trim; refuse empty names and names already used (ignoring capitals); otherwise { ok: true, habits } with { id, name, days: [] }", '''
// Adds a habit. Returns { ok: true, habits } or { ok: false, error }.
function addHabit(habits, name) {
  const clean = name.trim();
  if (clean === "") return { ok: false, error: "Enter a habit name." };
  if (habits.some((h) => h.name.toLowerCase() === clean.toLowerCase())) return { ok: false, error: "You already track that habit." };
  const id = habits.reduce((max, h) => Math.max(max, h.id), 0) + 1;
  return { ok: true, habits: [...habits, { id, name: clean, days: [] }] };
}
''', ret='{ ok: false, error: "Not written yet." }'),
 ],
 app=[
  sec(0, "", '''
const STORAGE_KEY = "jspa-habits";
const $ = (id) => document.querySelector("#" + id);
const plural = (n, word) => n + " " + word + (n === 1 ? "" : "s");
'''),
  sec(1, "header: Habit, the 7 dates (MM-DD), Streak, Rate, Remove. One row per habit: name, a toggle button per day (data-id, data-day, aria-pressed, aria-label 'Name on date'), td.streak, td.rate and a Delete button", '''
// Draws the grid from state.
function renderGrid() {
  const days = lastDays(TODAY, 7);
  const head = document.createElement("tr");
  for (const text of ["Habit", ...days.map((d) => d.slice(5)), "Streak", "Rate", "Remove"]) {
    const th = document.createElement("th");
    th.scope = "col";
    th.textContent = text;
    head.append(th);
  }
  $("grid").tHead.replaceChildren(head);
  const rows = habits.map((habit) => {
    const tr = document.createElement("tr");
    const name = document.createElement("th");
    name.scope = "row";
    name.textContent = habit.name;
    tr.append(name);
    for (const day of days) {
      const td = document.createElement("td");
      const b = document.createElement("button");
      b.type = "button";
      b.dataset.id = habit.id;
      b.dataset.day = day;
      b.setAttribute("aria-pressed", String(isDone(habit, day)));
      b.setAttribute("aria-label", habit.name + " on " + day);
      b.textContent = isDone(habit, day) ? "✓" : "–";
      td.append(b);
      tr.append(td);
    }
    const s = document.createElement("td");
    s.className = "streak";
    s.textContent = plural(streak(habit, TODAY), "day");
    const r = document.createElement("td");
    r.className = "rate";
    r.textContent = completionRate(habit, TODAY, 7) + "%";
    const del = document.createElement("td");
    const b = document.createElement("button");
    b.type = "button";
    b.className = "secondary";
    b.dataset.delete = habit.id;
    b.textContent = "Delete";
    b.setAttribute("aria-label", "Delete " + habit.name);
    del.append(b);
    tr.append(s, r, del);
    return tr;
  });
  $("grid").tBodies[0].replaceChildren(...rows);
}
'''),
  sec(2, "#summary shows 'n of m habits done today'", '''
// Draws the summary line.
function renderSummary() {
  $("summary").textContent = doneToday(habits, TODAY) + " of " + plural(habits.length, "habit") + " done today";
}
'''),
  sec(2, "one click listener on #grid: a day button toggles that day, a [data-delete] button removes the habit; then update()", '''
// Connects the grid buttons (event delegation).
function bindGrid() {
  $("grid").addEventListener("click", (event) => {
    const b = event.target.closest("button");
    if (!b) return;
    if (b.dataset.delete) {
      habits = habits.filter((h) => h.id !== Number(b.dataset.delete));
    } else {
      habits = toggleDay(habits, Number(b.dataset.id), b.dataset.day);
    }
    update();
  });
}
'''),
  sec(3, "submit: addHabit; show the error and aria-invalid, or clear the input and update()", '''
// Connects the add form.
function bindForm() {
  $("habit-form").addEventListener("submit", (event) => {
    event.preventDefault();
    const r = addHabit(habits, $("habit-name").value);
    $("habit-error").textContent = r.ok ? "" : r.error;
    $("habit-name").setAttribute("aria-invalid", String(!r.ok));
    if (!r.ok) return;
    habits = r.habits;
    $("habit-name").value = "";
    update();
  });
}
'''),
  sec(3, "localStorage.setItem(STORAGE_KEY, JSON.stringify(list))", '''
// Saves the habits.
function saveHabits(list) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(list));
}
'''),
  sec(3, "parse inside try/catch; accept an array of habits that each have a name and a days array; otherwise SAMPLE_HABITS", '''
// Loads the habits, or the samples when nothing valid is saved.
function loadHabits() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY));
    const valid = Array.isArray(saved) && saved.every((h) => typeof h.name === "string" && Array.isArray(h.days));
    return valid ? saved : SAMPLE_HABITS;
  } catch (e) {
    return SAMPLE_HABITS;
  }
}
''', ret="SAMPLE_HABITS"),
  sec(0, "", '''
function update() {
  saveHabits(habits);
  renderGrid();
  renderSummary();
}

let habits = loadHabits();
$("today").textContent = TODAY;
renderGrid();
renderSummary();
bindGrid();
bindForm();
'''),
 ],
 tests=[
  dict(stage=1, name="The last 7 days", kind="value", expr="[lastDays(TODAY, 7)[0], lastDays(TODAY, 7).at(-1), lastDays(TODAY, 7).length]", expect=["2026-03-04", "2026-03-10", 7]),
  dict(stage=1, name="Across a month end", kind="value", expr="lastDays('2026-03-02', 3)", expect=["2026-02-28", "2026-03-01", "2026-03-02"]),
  dict(stage=1, name="Done on a day", kind="value", expr="[isDone(SAMPLE_HABITS[0], TODAY), isDone(SAMPLE_HABITS[2], TODAY)]", expect=[True, False]),
  dict(stage=2, name="Toggling a day on and off", kind="value", expr="[toggleDay(SAMPLE_HABITS, 3, '2026-03-10')[2].days, toggleDay(SAMPLE_HABITS, 1, '2026-03-09')[0].days, SAMPLE_HABITS[0].days.length]", expect=[["2026-03-05", "2026-03-10"], ["2026-03-07", "2026-03-08", "2026-03-10"], 4]),
  dict(stage=2, name="Streaks (a streak survives until today ends)", kind="value", expr="SAMPLE_HABITS.map((h) => streak(h, TODAY))", expect=[4, 2, 0]),
  dict(stage=2, name="Completion rates", kind="value", expr="SAMPLE_HABITS.map((h) => completionRate(h, TODAY, 7))", expect=[57, 43, 14]),
  dict(stage=2, name="Done today", kind="value", expr="doneToday(SAMPLE_HABITS, TODAY)", expect=1),
  dict(stage=3, name="Adding a habit", kind="value", expr="(() => { const r = addHabit(SAMPLE_HABITS, '  Walk '); return [r.ok, r.habits.at(-1), SAMPLE_HABITS.length]; })()", expect=[True, {"id": 4, "name": "Walk", "days": []}, 3]),
  dict(stage=3, name="Empty and duplicate names are refused", kind="value", expr="[addHabit(SAMPLE_HABITS, ' ').error, addHabit(SAMPLE_HABITS, 'drink WATER').error]", expect=["Enter a habit name.", "You already track that habit."]),
 ],
 ui=[
  dict(stage=1, name="The grid shows 7 days per habit", kind="check", code="return document.querySelectorAll('#grid thead th').length === 11 && document.querySelectorAll('#grid tbody tr').length === 3 && document.querySelector('[aria-label=\"Drink water on 2026-03-10\"]').getAttribute('aria-pressed') === 'true' && document.querySelector('[aria-label=\"Stretch on 2026-03-10\"]').getAttribute('aria-pressed') === 'false'", expectText="11 headers, 3 rows, pressed states"),
  dict(stage=2, name="Streak, rate and summary", kind="check", code="const rows = document.querySelectorAll('#grid tbody tr'); return rows[0].querySelector('.streak').textContent === '4 days' && rows[0].querySelector('.rate').textContent === '57%' && rows[1].querySelector('.streak').textContent === '2 days' && document.querySelector('#summary').textContent === '1 of 3 habits done today'", expectText="4 days, 57%, 2 days, '1 of 3'"),
  dict(stage=2, name="Ticking today", kind="check", code="document.querySelector('[aria-label=\"Read 20 pages on 2026-03-10\"]').click(); const row = document.querySelectorAll('#grid tbody tr')[1]; return document.querySelector('[aria-label=\"Read 20 pages on 2026-03-10\"]').getAttribute('aria-pressed') === 'true' && row.querySelector('.streak').textContent === '3 days' && row.querySelector('.rate').textContent === '57%' && document.querySelector('#summary').textContent === '2 of 3 habits done today'", expectText="3 days, 57%, '2 of 3'"),
  dict(stage=2, name="A missed day breaks the streak", kind="check", code="document.querySelector('[aria-label=\"Drink water on 2026-03-09\"]').click(); const row = document.querySelectorAll('#grid tbody tr')[0]; return row.querySelector('.streak').textContent === '1 day' && row.querySelector('.rate').textContent === '43%'", expectText="1 day, 43%"),
  dict(stage=2, name="Deleting a habit", kind="check", code="document.querySelector('[aria-label=\"Delete Stretch\"]').click(); return document.querySelectorAll('#grid tbody tr').length === 2 && document.querySelector('#summary').textContent === '2 of 2 habits done today'", expectText="2 rows, '2 of 2'"),
  dict(stage=3, name="Adding a habit", kind="check", code="document.querySelector('#habit-name').value = 'Walk'; document.querySelector('#habit-form').requestSubmit(); const rows = document.querySelectorAll('#grid tbody tr'); return rows.length === 3 && rows[2].querySelector('.streak').textContent === '0 days' && rows[2].querySelector('.rate').textContent === '0%' && document.querySelector('#habit-name').value === ''", expectText="3 rows, Walk at 0 days"),
  dict(stage=3, name="Duplicates and empty names are refused", kind="check", code="const f = document.querySelector('#habit-form'); const i = document.querySelector('#habit-name'); i.value = 'walk '; f.requestSubmit(); const dup = document.querySelector('#habit-error').textContent; i.value = ''; f.requestSubmit(); return dup === 'You already track that habit.' && document.querySelector('#habit-error').textContent === 'Enter a habit name.' && i.getAttribute('aria-invalid') === 'true' && document.querySelectorAll('#grid tbody tr').length === 3", expectText="both errors, still 3 rows"),
  dict(stage=3, name="Habits are saved", kind="check", code="const saved = JSON.parse(localStorage.getItem('jspa-habits')); return Array.isArray(saved) && saved.length === 3 && saved[2].name === 'Walk'", expectText="jspa-habits holds 3 habits"),
  dict(stage=3, name="Broken saved data falls back to the samples", kind="check", code="localStorage.setItem('jspa-habits', '{\"a\":1}'); const ok = loadHabits() === SAMPLE_HABITS; localStorage.removeItem('jspa-habits'); return ok", expectText="SAMPLE_HABITS"),
 ],
 stages=[
  dict(n=1, slug="grid", title="The 7-day grid", lessons=["lesson-067", "lesson-054", "lesson-055"], goal="Work with date strings and draw a grid of toggle buttons.", concepts=["date arithmetic in UTC", "tables built from data", "aria-pressed", "accessible labels"],
       steps=["Discover the problem: dates as text are easy to store and compare.", "Implement lastDays and isDone.", "Implement renderGrid with a labelled toggle button per day.", "Run the tests."]),
  dict(n=2, slug="streaks", title="Streaks and toggling", lessons=["lesson-059", "lesson-073", "lesson-066"], goal="Tick days, count streaks and rates, and delete habits.", concepts=["while loops over dates", "event delegation with data attributes", "derived values"],
       steps=["Implement toggleDay, streak, completionRate and doneToday.", "Implement renderSummary and bindGrid.", "Press Run App and tick a few days.", "Run the tests."]),
  dict(n=3, slug="add-and-save", title="Add habits and save", lessons=["lesson-064", "lesson-065", "lesson-068"], goal="Add habits safely and keep everything between visits.", concepts=["duplicate checks", "accessible errors", "localStorage", "validating saved data"],
       steps=["Implement addHabit.", "Implement bindForm, saveHabits and loadHabits.", "Run all the tests.", "Try an extension: use the real date instead of TODAY."]),
 ],
 troubleshooting=[("Dates are one day off.", "Build dates with 'T00:00:00Z' and use the UTC methods, so your time zone does not shift them."), ("The streak is 0 although yesterday was ticked.", "When today is not ticked yet, start counting from yesterday."), ("A click on a ✓ does nothing after the first change.", "renderGrid replaces the buttons; keep one listener on the table and use event.target.closest('button').")],
 extensions=["Use the real date: new Date().toISOString().slice(0, 10).", "Show the longest streak ever as well as the current one.", "Let the user choose 7, 14 or 30 days."],
 prompts=prompts("Habit Tracking Application", "explain why dates are stored as 'YYYY-MM-DD' strings here.", "check my streak function with a habit ticked only today and one ticked only yesterday.", "show the longest streak."),
 sampleData={"habits.json": [{"id": 1, "name": "Drink water", "days": ["2026-03-09", "2026-03-10"]}]},
 demo="document.querySelector('[aria-label=\"Stretch on 2026-03-10\"]').click();",
)

# ---------------------------------------------------------------- Project 28
P28 = dict(
 number=28, level=3, appTitle="Interactive Shopping Cart", logicFile="cart.js",
 logicIntro="cart state. Prices are whole cents so sums never pick up floating-point errors.",
 appIntro="draws the products and the cart, and handles adding, quantities, removing and discount codes. You write this file.",
 summary="A shopping cart rendered from state: add products, change quantities, remove lines, apply a discount code with rules, and see shipping and totals update. Saved in localStorage.",
 problem="A small stationery shop needs a cart page. Prices must add up exactly, quantities have limits, discount codes have conditions, shipping is free above a threshold, and the cart must survive a page reload.",
 scope=SCOPE,
 requirements=["Store prices in cents and format them as $0.00 only for display.", "The cart is an array of { id, qty }; lines join it with the product list.", "Add a product (quantity at most 10), change a quantity (0 removes the line), remove a line.", "Codes: SAVE10 is 10% off; FIVEOFF is $5.00 off a subtotal of at least $20.00. Codes ignore spaces and capitals.", "Shipping is $3.99, free when the total after discount is $30.00 or more, and $0 for an empty cart.", "Announce additions, show code messages accessibly and save the cart."],
 userStories=["As a shopper, I want to see my total change as I edit quantities.", "As a shopper, I want to know why a code did not work.", "As a shopper, I want my cart kept if I close the tab."],
 acceptance=["The cart starts with 2 Notebooks and 1 Sticky notes: subtotal $10.99.", "Adding the Desk lamp gives $35.98.", "FIVEOFF on $24.99 gives $5.00 off and a total of $23.98.", "An unknown code shows 'That code is not valid.'"],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Product list, cart table, totals, code form."}, {"name": "State", "file": "cart.js", "role": "Money, lines, quantities, codes, totals. Your work."}, {"name": "View and events", "file": "app.js", "role": "Rendering, events, storage. Your work."}],
 flow="Click/change → cart = addToCart / setQty / removeFromCart(cart, …) → save → renderCart() + renderTotals()",
 html='''
<main class="app wide">
  <h1>Stationery Shop</h1>
  <div class="shop">
    <section aria-labelledby="products-title">
      <h2 id="products-title">Products</h2>
      <ul id="products" class="list"></ul>
    </section>
    <section aria-labelledby="cart-title">
      <h2 id="cart-title">Your cart</h2>
      <p id="cart-empty">Your cart is empty.</p>
      <table id="cart-table">
        <thead><tr><th scope="col">Item</th><th scope="col">Qty</th><th scope="col" class="num">Total</th><th scope="col">Remove</th></tr></thead>
        <tbody id="cart-body"></tbody>
      </table>
      <form id="code-form" class="row" novalidate>
        <div class="field" style="flex:1"><label for="code">Discount code</label><input id="code" autocomplete="off" aria-describedby="code-msg"></div>
        <button type="submit" class="secondary">Apply</button>
      </form>
      <p id="code-msg" class="small" role="status"></p>
      <dl class="result">
        <dt>Subtotal</dt><dd id="subtotal"></dd>
        <dt>Discount</dt><dd id="discount"></dd>
        <dt>Shipping</dt><dd id="shipping"></dd>
        <dt>Total</dt><dd id="total"></dd>
      </dl>
      <p id="announce" class="small muted" role="status"></p>
    </section>
  </div>
</main>
''',
 css=".app.wide { max-width: 900px; }\n.shop { display: grid; grid-template-columns: 1fr 1.4fr; gap: 16px; }\n@media (max-width: 640px) { .shop { grid-template-columns: 1fr; } }\n#cart-body input { width: 4em; }",
 logic=[
  sec(0, "", '''
// Fictional products. Prices are in cents.
const PRODUCTS = [
  { id: "p1", name: "Notebook", price: 450 },
  { id: "p2", name: "Gel pens (3 pack)", price: 325 },
  { id: "p3", name: "Desk lamp", price: 2499 },
  { id: "p4", name: "Sticky notes", price: 199 },
];
const SAMPLE_CART = [{ id: "p1", qty: 2 }, { id: "p4", qty: 1 }];
const MAX_QTY = 10;
const SHIPPING = 399;
const FREE_SHIPPING_FROM = 3000;
const CODES = {
  SAVE10: { type: "percent", value: 10 },
  FIVEOFF: { type: "fixed", value: 500, min: 2000 },
};
'''),
  sec(1, "cents → '$d.cc' (use toFixed(2) on cents / 100)", '''
// Formats cents for display.
function formatMoney(cents) {
  return "$" + (cents / 100).toFixed(2);
}
''', ret='""'),
  sec(1, "for each cart item find its product (skip unknown ids) and return { id, name, price, qty, total }", '''
// Joins the cart with the product list.
function cartLines(cart, products) {
  const lines = [];
  for (const item of cart) {
    const p = products.find((x) => x.id === item.id);
    if (p) lines.push({ id: p.id, name: p.name, price: p.price, qty: item.qty, total: p.price * item.qty });
  }
  return lines;
}
''', ret="[]"),
  sec(1, "the sum of every line's total", '''
// Sum of the line totals in cents.
function subtotal(lines) {
  return lines.reduce((sum, l) => sum + l.total, 0);
}
''', ret="0"),
  sec(2, "if the product is in the cart add 1 (at most MAX_QTY), otherwise append { id, qty: 1 }; return a new array", '''
// Adds one of a product.
function addToCart(cart, id) {
  if (cart.some((i) => i.id === id)) {
    return cart.map((i) => (i.id === id ? { ...i, qty: Math.min(i.qty + 1, MAX_QTY) } : i));
  }
  return [...cart, { id, qty: 1 }];
}
''', ret="cart"),
  sec(2, "not a whole number → the same cart; 0 or less → remove the line; otherwise set qty (at most MAX_QTY)", '''
// Sets a line's quantity.
function setQty(cart, id, qty) {
  if (!Number.isInteger(qty)) return cart;
  if (qty <= 0) return removeFromCart(cart, id);
  return cart.map((i) => (i.id === id ? { ...i, qty: Math.min(qty, MAX_QTY) } : i));
}
''', ret="cart"),
  sec(2, "filter out the line", '''
// Removes a line.
function removeFromCart(cart, id) {
  return cart.filter((i) => i.id !== id);
}
''', ret="cart"),
  sec(3, "normalise the code (trim, upper case); unknown → not valid; below min → explain the minimum; percent → rounded share; fixed → value. Return { ok, discount, message }", '''
// Checks a discount code against a subtotal.
function applyCode(code, sub) {
  const name = code.trim().toUpperCase();
  const rule = CODES[name];
  if (!rule) return { ok: false, discount: 0, message: "That code is not valid." };
  if (rule.min && sub < rule.min) return { ok: false, discount: 0, message: name + " needs a subtotal of " + formatMoney(rule.min) + "." };
  if (rule.type === "percent") return { ok: true, discount: Math.round((sub * rule.value) / 100), message: name + ": " + rule.value + "% off." };
  return { ok: true, discount: Math.min(rule.value, sub), message: name + ": " + formatMoney(rule.value) + " off." };
}
''', ret='{ ok: false, discount: 0, message: "" }'),
  sec(3, "shipping is 0 for an empty cart or when subtotal - discount reaches FREE_SHIPPING_FROM, otherwise SHIPPING; return { subtotal, discount, shipping, total }", '''
// Final totals in cents.
function totals(sub, discount) {
  const after = sub - discount;
  const shipping = sub === 0 || after >= FREE_SHIPPING_FROM ? 0 : SHIPPING;
  return { subtotal: sub, discount, shipping, total: after + shipping };
}
''', ret="{ subtotal: sub, discount, shipping: 0, total: sub - discount }"),
 ],
 app=[
  sec(0, "", '''
const STORAGE_KEY = "jspa-cart";
const $ = (id) => document.querySelector("#" + id);
let code = ""; // the accepted discount code, if any
'''),
  sec(1, "one <li> per product: name, formatMoney(price) and an Add button with data-id and aria-label 'Add Name to cart'", '''
// Draws the product list.
function renderProducts() {
  $("products").replaceChildren(...PRODUCTS.map((p) => {
    const li = document.createElement("li");
    const text = document.createElement("span");
    text.textContent = p.name + " · " + formatMoney(p.price);
    const b = document.createElement("button");
    b.type = "button";
    b.dataset.id = p.id;
    b.textContent = "Add";
    b.setAttribute("aria-label", "Add " + p.name + " to cart");
    li.append(text, b);
    return li;
  }));
}
'''),
  sec(1, "show #cart-empty or the table; one row per line: name, a number input (data-id, aria-label 'Quantity of Name'), td.line-total, a Remove button; set #subtotal", '''
// Draws the cart table.
function renderCart() {
  const lines = cartLines(cart, PRODUCTS);
  $("cart-empty").hidden = lines.length > 0;
  $("cart-table").hidden = lines.length === 0;
  $("cart-body").replaceChildren(...lines.map((l) => {
    const tr = document.createElement("tr");
    const name = document.createElement("td");
    name.textContent = l.name;
    const qtyCell = document.createElement("td");
    const qty = document.createElement("input");
    qty.type = "number";
    qty.min = "0";
    qty.max = String(MAX_QTY);
    qty.value = String(l.qty);
    qty.dataset.id = l.id;
    qty.setAttribute("aria-label", "Quantity of " + l.name);
    qtyCell.append(qty);
    const total = document.createElement("td");
    total.className = "num line-total";
    total.textContent = formatMoney(l.total);
    const rm = document.createElement("td");
    const b = document.createElement("button");
    b.type = "button";
    b.className = "secondary";
    b.dataset.remove = l.id;
    b.textContent = "Remove";
    b.setAttribute("aria-label", "Remove " + l.name);
    rm.append(b);
    tr.append(name, qtyCell, total, rm);
    return tr;
  }));
  $("subtotal").textContent = formatMoney(subtotal(lines));
}
'''),
  sec(2, "a click listener on #products (add + announce 'Name added.'), a change listener on #cart-body (setQty with Number(value)) and a click listener on #cart-body for Remove; each calls update()", '''
// Connects the product and cart events (event delegation).
function bindEvents() {
  $("products").addEventListener("click", (event) => {
    const b = event.target.closest("button[data-id]");
    if (!b) return;
    cart = addToCart(cart, b.dataset.id);
    $("announce").textContent = PRODUCTS.find((p) => p.id === b.dataset.id).name + " added.";
    update();
  });
  $("cart-body").addEventListener("change", (event) => {
    if (!event.target.matches("input[data-id]")) return;
    cart = setQty(cart, event.target.dataset.id, Number(event.target.value));
    update();
  });
  $("cart-body").addEventListener("click", (event) => {
    const b = event.target.closest("button[data-remove]");
    if (!b) return;
    cart = removeFromCart(cart, b.dataset.remove);
    update();
  });
}
'''),
  sec(3, "work out the subtotal, check the accepted code with applyCode, then show discount, shipping ('Free' when 0 and the cart is not empty) and total", '''
// Draws the totals.
function renderTotals() {
  const sub = subtotal(cartLines(cart, PRODUCTS));
  const check = code ? applyCode(code, sub) : null;
  if (check && !check.ok) $("code-msg").textContent = check.message;
  const t = totals(sub, check && check.ok ? check.discount : 0);
  $("discount").textContent = formatMoney(t.discount);
  $("shipping").textContent = t.shipping === 0 && sub > 0 ? "Free" : formatMoney(t.shipping);
  $("total").textContent = formatMoney(t.total);
}
'''),
  sec(3, "submit: applyCode on the current subtotal; keep the code only when ok; show the message and aria-invalid; renderTotals()", '''
// Connects the discount code form.
function bindCode() {
  $("code-form").addEventListener("submit", (event) => {
    event.preventDefault();
    const r = applyCode($("code").value, subtotal(cartLines(cart, PRODUCTS)));
    code = r.ok ? $("code").value : "";
    $("code-msg").textContent = r.message;
    $("code").setAttribute("aria-invalid", String(!r.ok));
    renderTotals();
  });
}
'''),
  sec(3, "localStorage.setItem(STORAGE_KEY, JSON.stringify(list))", '''
// Saves the cart.
function saveCart(list) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(list));
}
'''),
  sec(3, "parse inside try/catch; accept an array of { id: string, qty: whole number }; otherwise SAMPLE_CART", '''
// Loads the cart, or the sample when nothing valid is saved.
function loadCart() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY));
    const valid = Array.isArray(saved) && saved.every((i) => typeof i.id === "string" && Number.isInteger(i.qty));
    return valid ? saved : SAMPLE_CART;
  } catch (e) {
    return SAMPLE_CART;
  }
}
''', ret="SAMPLE_CART"),
  sec(0, "", '''
function update() {
  saveCart(cart);
  renderCart();
  renderTotals();
}

let cart = loadCart();
renderProducts();
renderCart();
renderTotals();
bindEvents();
bindCode();
'''),
 ],
 tests=[
  dict(stage=1, name="Formatting money", kind="value", expr="[formatMoney(450), formatMoney(0), formatMoney(123456)]", expect=["$4.50", "$0.00", "$1234.56"]),
  dict(stage=1, name="Cart lines", kind="value", expr="cartLines(SAMPLE_CART, PRODUCTS)", expect=[{"id": "p1", "name": "Notebook", "price": 450, "qty": 2, "total": 900}, {"id": "p4", "name": "Sticky notes", "price": 199, "qty": 1, "total": 199}]),
  dict(stage=1, name="Unknown products are skipped; subtotal", kind="value", expr="[cartLines([{ id: 'zz', qty: 1 }], PRODUCTS), subtotal(cartLines(SAMPLE_CART, PRODUCTS))]", expect=[[], 1099]),
  dict(stage=2, name="Adding products", kind="value", expr="[addToCart(SAMPLE_CART, 'p1')[0].qty, addToCart(SAMPLE_CART, 'p3').at(-1), addToCart([{ id: 'p1', qty: 10 }], 'p1')[0].qty, SAMPLE_CART[0].qty]", expect=[3, {"id": "p3", "qty": 1}, 10, 2]),
  dict(stage=2, name="Setting quantities", kind="value", expr="[setQty(SAMPLE_CART, 'p1', 5)[0].qty, setQty(SAMPLE_CART, 'p1', 0).map((i) => i.id), setQty(SAMPLE_CART, 'p1', 40)[0].qty, setQty(SAMPLE_CART, 'p1', NaN) === SAMPLE_CART, setQty(SAMPLE_CART, 'p1', 2.5) === SAMPLE_CART]", expect=[5, ["p4"], 10, True, True]),
  dict(stage=2, name="Removing a line", kind="value", expr="removeFromCart(SAMPLE_CART, 'p4')", expect=[{"id": "p1", "qty": 2}]),
  dict(stage=3, name="Valid codes", kind="value", expr="[applyCode(' save10 ', 1225), applyCode('FIVEOFF', 2500)]", expect=[{"ok": True, "discount": 123, "message": "SAVE10: 10% off."}, {"ok": True, "discount": 500, "message": "FIVEOFF: $5.00 off."}]),
  dict(stage=3, name="Codes that are refused", kind="value", expr="[applyCode('FIVEOFF', 1099), applyCode('NOPE', 100)]", expect=[{"ok": False, "discount": 0, "message": "FIVEOFF needs a subtotal of $20.00."}, {"ok": False, "discount": 0, "message": "That code is not valid."}]),
  dict(stage=3, name="Shipping and totals", kind="value", expr="[totals(1099, 0), totals(3500, 350), totals(0, 0)]", expect=[{"subtotal": 1099, "discount": 0, "shipping": 399, "total": 1498}, {"subtotal": 3500, "discount": 350, "shipping": 0, "total": 3150}, {"subtotal": 0, "discount": 0, "shipping": 0, "total": 0}]),
 ],
 ui=[
  dict(stage=1, name="Products and the cart are rendered", kind="check", code="return document.querySelectorAll('#products li').length === 4 && document.querySelector('#products li').textContent.includes('$4.50') && document.querySelectorAll('#cart-body tr').length === 2 && document.querySelector('#subtotal').textContent === '$10.99' && document.querySelector('#cart-empty').hidden", expectText="4 products, 2 lines, $10.99"),
  dict(stage=1, name="An empty cart shows a message", kind="check", code="cart = []; renderCart(); const ok = !document.querySelector('#cart-empty').hidden && document.querySelector('#cart-table').hidden && document.querySelector('#subtotal').textContent === '$0.00'; cart = loadCart(); renderCart(); return ok", expectText="message shown, table hidden"),
  dict(stage=2, name="Adding the desk lamp", kind="check", code="document.querySelector('[aria-label=\"Add Desk lamp to cart\"]').click(); return document.querySelectorAll('#cart-body tr').length === 3 && document.querySelector('#subtotal').textContent === '$35.98' && document.querySelector('#announce').textContent === 'Desk lamp added.'", expectText="3 lines, $35.98, announced"),
  dict(stage=2, name="Changing a quantity", kind="check", code="const q = document.querySelector('[aria-label=\"Quantity of Notebook\"]'); q.value = '4'; q.dispatchEvent(new Event('change', { bubbles: true })); return document.querySelector('#subtotal').textContent === '$44.98' && document.querySelector('#cart-body tr td.line-total').textContent === '$18.00'", expectText="$44.98, Notebook line $18.00"),
  dict(stage=2, name="Removing and zero quantities", kind="check", code="document.querySelector('[aria-label=\"Remove Sticky notes\"]').click(); const after = document.querySelector('#subtotal').textContent; const q = document.querySelector('[aria-label=\"Quantity of Notebook\"]'); q.value = '0'; q.dispatchEvent(new Event('change', { bubbles: true })); return after === '$42.99' && document.querySelectorAll('#cart-body tr').length === 1 && document.querySelector('#subtotal').textContent === '$24.99'", expectText="$42.99, then 1 line at $24.99"),
  dict(stage=3, name="Totals with shipping", kind="check", code="return document.querySelector('#discount').textContent === '$0.00' && document.querySelector('#shipping').textContent === '$3.99' && document.querySelector('#total').textContent === '$28.98'", expectText="$0.00, $3.99, $28.98"),
  dict(stage=3, name="Applying FIVEOFF", kind="check", code="document.querySelector('#code').value = ' fiveoff'; document.querySelector('#code-form').requestSubmit(); return document.querySelector('#code-msg').textContent === 'FIVEOFF: $5.00 off.' && document.querySelector('#discount').textContent === '$5.00' && document.querySelector('#total').textContent === '$23.98' && document.querySelector('#code').getAttribute('aria-invalid') === 'false'", expectText="$5.00 off, total $23.98"),
  dict(stage=3, name="An unknown code", kind="check", code="document.querySelector('#code').value = 'nope'; document.querySelector('#code-form').requestSubmit(); return document.querySelector('#code-msg').textContent === 'That code is not valid.' && document.querySelector('#code').getAttribute('aria-invalid') === 'true' && document.querySelector('#total').textContent === '$28.98'", expectText="message, aria-invalid, total back to $28.98"),
  dict(stage=3, name="The cart is saved", kind="check", code="return localStorage.getItem('jspa-cart') === JSON.stringify([{ id: 'p3', qty: 1 }])", expectText="[{\"id\":\"p3\",\"qty\":1}]"),
  dict(stage=3, name="Broken saved data falls back to the sample", kind="check", code="localStorage.setItem('jspa-cart', '{\"id\":1}'); const ok = loadCart() === SAMPLE_CART; localStorage.removeItem('jspa-cart'); return ok", expectText="SAMPLE_CART"),
 ],
 stages=[
  dict(n=1, slug="render", title="Products and cart", lessons=["lesson-071", "lesson-067", "lesson-054"], goal="Join the cart with the products and draw both, with exact money.", concepts=["money in cents", "joining data", "tables from state"],
       steps=["Discover the problem: 0.1 + 0.2 is not 0.3, so prices are stored in cents.", "Implement formatMoney, cartLines and subtotal.", "Implement renderProducts and renderCart.", "Run the tests."]),
  dict(n=2, slug="change", title="Add, change and remove", lessons=["lesson-059", "lesson-062", "lesson-073"], goal="Change the cart through buttons and number inputs.", concepts=["event delegation", "change events", "clamping values", "live regions"],
       steps=["Implement addToCart, setQty and removeFromCart.", "Implement bindEvents with delegated listeners.", "Press Run App and fill the cart.", "Run the tests."]),
  dict(n=3, slug="codes-and-totals", title="Codes, shipping and saving", lessons=["lesson-064", "lesson-065", "lesson-068"], goal="Apply discount rules, add shipping and save the cart.", concepts=["business rules", "rule tables", "accessible messages", "localStorage"],
       steps=["Implement applyCode and totals.", "Implement renderTotals, bindCode, saveCart and loadCart.", "Run all the tests.", "Try an extension: a new kind of code."]),
 ],
 troubleshooting=[("Totals show values like 35.980000000000004.", "Keep prices in cents and only divide by 100 in formatMoney."), ("Typing a quantity does nothing.", "Listen for change on #cart-body; the inputs are replaced on every render."), ("A code still applies after removing items.", "renderTotals checks the code again against the new subtotal.")],
 extensions=["Add a BUY2GET1 code for notebooks.", "Show how much more to spend for free shipping.", "Keep the accepted code in storage too."],
 prompts=prompts("Interactive Shopping Cart", "explain why the cart stores prices in cents.", "check my discount rules for edge cases such as a discount larger than the subtotal.", "show how much more to spend for free shipping."),
 sampleData={"cart.json": [{"id": "p1", "qty": 2}, {"id": "p4", "qty": 1}]},
 demo="document.querySelector('[aria-label=\"Add Desk lamp to cart\"]').click();",
)

# ---------------------------------------------------------------- Project 29
P29 = dict(
 number=29, level=3, appTitle="Personal Productivity Dashboard", logicFile="dashboard.js",
 logicIntro="dashboard state. Pure functions for each widget's data and for the widget settings.",
 appIntro="builds the widgets from small reusable component functions and handles the settings. You write this file.",
 summary="A dashboard made of reusable widget components: today's tasks, a water counter, a quote of the day and focus hours. Widgets can be shown, hidden and reordered, and everything is saved.",
 problem="A personal start page is a good test of component thinking: each widget is a function that returns an element, the dashboard draws whichever widgets are switched on in the chosen order, and settings must load safely even when old or broken data is in storage.",
 scope=SCOPE,
 requirements=["A card(title, body) component returns a labelled <section class=\"widget\">; every widget uses it.", "Widgets: Today's tasks (with a done summary and checkboxes), Water (0 to 12 glasses), Quote of the day, Focus hours (bars sized by percentage).", "Settings: a checkbox per widget to show or hide it, and Up/Down buttons to reorder.", "Save settings, order, water and tasks; on load keep only valid values and fall back to the defaults."],
 userStories=["As a user, I want to hide widgets I do not use.", "As a user, I want my most important widget first.", "As a user, I want the page to look the same tomorrow."],
 acceptance=["The dashboard starts with Tasks, Water and Quote; Focus hours is hidden.", "Ticking 'Draft the report' changes '2 of 5 done' to '3 of 5 done'.", "Moving Quote of the day up puts it second.", "Saved settings with wrong types are replaced by the defaults."],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Settings panel and the widget area."}, {"name": "State", "file": "dashboard.js", "role": "Widget data, settings, order, validation. Your work."}, {"name": "Components", "file": "app.js", "role": "card() and the widget functions, settings, events, storage. Your work."}],
 flow="Event → state = { ...state, settings / order / water / tasks: new value } → saveState → renderSettings() + renderDashboard() (each visible widget built by its component function)",
 html='''
<main class="app wide">
  <h1>My Dashboard</h1>
  <details id="settings-box" open>
    <summary>Widgets</summary>
    <ul id="settings" class="list"></ul>
  </details>
  <div id="widgets" class="widgets"></div>
</main>
''',
 css=".app.wide { max-width: 900px; }\n.widgets { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 12px; margin-top: 12px; }\n.widget { border: 1px solid #dde2ea; border-radius: 12px; padding: 10px 14px; background: #fff; }\n.widget h2 { margin-top: 0; }\n.track { background: #e7ebf3; border-radius: 6px; height: 10px; flex: 1; }\n.bar { background: #2f5bd3; height: 10px; border-radius: 6px; }\n.hours li { border: 0; padding: 2px 0; }\nblockquote { margin: 0; font-style: italic; }",
 logic=[
  sec(0, "", '''
const WIDGETS = { tasks: "Today's tasks", water: "Water", quote: "Quote of the day", hours: "Focus hours" };
const DEFAULT_ORDER = ["tasks", "water", "quote", "hours"];
const DEFAULT_SETTINGS = { tasks: true, water: true, quote: true, hours: false };
const MAX_WATER = 12;
// Fictional sample data. DAY_NUMBER stands in for "today" so the quote is predictable.
const DAY_NUMBER = 45;
const QUOTES = ["Small steps every day.", "Done is better than perfect.", "Focus on one thing at a time."];
const SAMPLE_TASKS = [
  { text: "Reply to Sam", done: true },
  { text: "Draft the report", done: false },
  { text: "Book the dentist", done: true },
  { text: "Tidy the desk", done: false },
  { text: "Plan tomorrow", done: false },
];
const HOURS = [
  { day: "Mon", hours: 3 }, { day: "Tue", hours: 5 }, { day: "Wed", hours: 2.5 }, { day: "Thu", hours: 4 }, { day: "Fri", hours: 1 },
];
'''),
  sec(1, "'d of n done', or 'No tasks today' for an empty list", '''
// Summary text for the tasks widget.
function taskSummary(tasks) {
  if (tasks.length === 0) return "No tasks today";
  return tasks.filter((t) => t.done).length + " of " + tasks.length + " done";
}
''', ret='""'),
  sec(1, "the quote at dayNumber modulo the number of quotes", '''
// The quote for a given day.
function quoteFor(dayNumber, quotes) {
  return quotes[dayNumber % quotes.length];
}
''', ret='""'),
  sec(1, "for each entry { day, hours, percent } where percent = hours / the largest hours * 100, rounded", '''
// Bar sizes for the focus hours chart.
function hoursBars(entries) {
  const max = Math.max(0, ...entries.map((e) => e.hours));
  return entries.map((e) => ({ day: e.day, hours: e.hours, percent: max ? Math.round((e.hours / max) * 100) : 0 }));
}
''', ret="[]"),
  sec(2, "a copy of settings with this widget flipped", '''
// Shows or hides a widget.
function toggleWidget(settings, name) {
  return { ...settings, [name]: !settings[name] };
}
''', ret="settings"),
  sec(2, "the names in order whose setting is true", '''
// The widgets to draw, in order.
function visibleWidgets(settings, order) {
  return order.filter((name) => settings[name]);
}
''', ret="order"),
  sec(2, "swap the widget with its neighbour (dir -1 up, +1 down) in a copy; unchanged at the ends", '''
// Moves a widget up or down.
function moveWidget(order, name, dir) {
  const i = order.indexOf(name);
  const j = i + dir;
  if (i === -1 || j < 0 || j >= order.length) return order;
  const copy = [...order];
  [copy[i], copy[j]] = [copy[j], copy[i]];
  return copy;
}
''', ret="order"),
  sec(2, "n + delta kept between 0 and MAX_WATER", '''
// Changes the water count.
function changeWater(n, delta) {
  return Math.min(MAX_WATER, Math.max(0, n + delta));
}
''', ret="n"),
  sec(2, "a copy where the task at index has done flipped", '''
// Ticks or unticks a task.
function toggleTask(tasks, index) {
  return tasks.map((t, i) => (i === index ? { ...t, done: !t.done } : t));
}
''', ret="tasks"),
  sec(3, "start from a copy of defaults and take only saved values for known keys that are true or false", '''
// Keeps only valid saved settings.
function mergeSettings(saved, defaults) {
  const result = { ...defaults };
  if (saved && typeof saved === "object") {
    for (const key of Object.keys(defaults)) {
      if (typeof saved[key] === "boolean") result[key] = saved[key];
    }
  }
  return result;
}
''', ret="defaults"),
  sec(3, "accept saved only if it is an array holding exactly the default names (any order); otherwise a copy of defaults", '''
// Keeps the saved order only if it is complete and valid.
function validOrder(saved, defaults) {
  const ok = Array.isArray(saved) && saved.length === defaults.length && defaults.every((name) => saved.includes(name));
  return ok ? [...saved] : [...defaults];
}
''', ret="defaults"),
 ],
 app=[
  sec(0, "", '''
const STORAGE_KEY = "jspa-dashboard";
const $ = (id) => document.querySelector("#" + id);
let cardCount = 0;

function defaultState() {
  return { settings: { ...DEFAULT_SETTINGS }, order: [...DEFAULT_ORDER], water: 0, tasks: SAMPLE_TASKS };
}
'''),
  sec(1, "create <section class=\"widget\">, an <h2> with a unique id, aria-labelledby pointing at it, then append body", '''
// Reusable component: a titled, labelled widget.
function card(title, body) {
  const section = document.createElement("section");
  section.className = "widget";
  const h2 = document.createElement("h2");
  h2.id = "widget-title-" + ++cardCount;
  h2.textContent = title;
  section.setAttribute("aria-labelledby", h2.id);
  section.append(h2, body);
  return section;
}
'''),
  sec(1, "a <p class=\"summary\"> with taskSummary and a list of checkboxes (data-index) wrapped in labels; return card(WIDGETS.tasks, body)", '''
// Widget: today's tasks.
function tasksWidget() {
  const body = document.createElement("div");
  const summary = document.createElement("p");
  summary.className = "summary";
  summary.textContent = taskSummary(state.tasks);
  const list = document.createElement("ul");
  list.className = "list";
  state.tasks.forEach((task, i) => {
    const li = document.createElement("li");
    const label = document.createElement("label");
    const box = document.createElement("input");
    box.type = "checkbox";
    box.checked = task.done;
    box.dataset.index = i;
    label.append(box, " " + task.text);
    li.append(label);
    list.append(li);
  });
  body.append(summary, list);
  return card(WIDGETS.tasks, body);
}
'''),
  sec(1, "<p id=\"water-count\"> ('1 glass' / 'n glasses') and two buttons with data-action water-remove / water-add and aria-labels", '''
// Widget: water counter.
function waterWidget() {
  const body = document.createElement("div");
  const count = document.createElement("p");
  count.id = "water-count";
  count.setAttribute("aria-live", "polite");
  count.textContent = state.water + (state.water === 1 ? " glass" : " glasses");
  const row = document.createElement("div");
  row.className = "row";
  for (const [action, text, label] of [["water-remove", "−", "Remove a glass of water"], ["water-add", "+", "Add a glass of water"]]) {
    const b = document.createElement("button");
    b.type = "button";
    b.dataset.action = action;
    b.textContent = text;
    b.setAttribute("aria-label", label);
    row.append(b);
  }
  body.append(count, row);
  return card(WIDGETS.water, body);
}
'''),
  sec(1, "a <blockquote> with quoteFor(DAY_NUMBER, QUOTES)", '''
// Widget: quote of the day.
function quoteWidget() {
  const q = document.createElement("blockquote");
  q.textContent = quoteFor(DAY_NUMBER, QUOTES);
  return card(WIDGETS.quote, q);
}
'''),
  sec(1, "a list with one row per hoursBars entry: the day, a .track holding a .bar with style.width = percent + '%', and the hours", '''
// Widget: focus hours as a bar chart.
function hoursWidget() {
  const list = document.createElement("ul");
  list.className = "list hours";
  for (const b of hoursBars(HOURS)) {
    const li = document.createElement("li");
    const day = document.createElement("span");
    day.textContent = b.day;
    const track = document.createElement("div");
    track.className = "track";
    const bar = document.createElement("div");
    bar.className = "bar";
    bar.style.width = b.percent + "%";
    track.append(bar);
    const value = document.createElement("span");
    value.textContent = b.hours + " h";
    li.append(day, track, value);
    list.append(li);
  }
  return card(WIDGETS.hours, list);
}
'''),
  sec(1, "clear #widgets and append BUILDERS[name]() for each visible widget, setting data-widget on each", '''
// Draws the visible widgets in order.
function renderDashboard() {
  const els = visibleWidgets(state.settings, state.order).map((name) => {
    const el = BUILDERS[name]();
    el.dataset.widget = name;
    return el;
  });
  $("widgets").replaceChildren(...els);
}
'''),
  sec(2, "one <li> per widget in order: a labelled checkbox (id show-name, data-widget) and Up/Down buttons (data-move, data-dir, aria-label 'Move Title up/down')", '''
// Draws the settings list.
function renderSettings() {
  $("settings").replaceChildren(...state.order.map((name) => {
    const li = document.createElement("li");
    const label = document.createElement("label");
    const box = document.createElement("input");
    box.type = "checkbox";
    box.id = "show-" + name;
    box.dataset.widget = name;
    box.checked = state.settings[name];
    label.append(box, " " + WIDGETS[name]);
    const row = document.createElement("span");
    row.className = "row";
    for (const [dir, text, word] of [[-1, "↑", "up"], [1, "↓", "down"]]) {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "secondary";
      b.dataset.move = name;
      b.dataset.dir = dir;
      b.textContent = text;
      b.setAttribute("aria-label", "Move " + WIDGETS[name] + " " + word);
      row.append(b);
    }
    li.append(label, row);
    return li;
  }));
}
'''),
  sec(2, "delegated listeners: #settings change (toggleWidget) and click (moveWidget); #widgets click (water buttons) and change (task checkboxes). Each builds a new state and calls update()", '''
// Connects the settings and the widgets.
function bindEvents() {
  $("settings").addEventListener("change", (event) => {
    const name = event.target.dataset.widget;
    if (name) update({ ...state, settings: toggleWidget(state.settings, name) });
  });
  $("settings").addEventListener("click", (event) => {
    const b = event.target.closest("button[data-move]");
    if (b) update({ ...state, order: moveWidget(state.order, b.dataset.move, Number(b.dataset.dir)) });
  });
  $("widgets").addEventListener("click", (event) => {
    const b = event.target.closest("button[data-action]");
    if (!b) return;
    update({ ...state, water: changeWater(state.water, b.dataset.action === "water-add" ? 1 : -1) });
  });
  $("widgets").addEventListener("change", (event) => {
    if (event.target.dataset.index === undefined) return;
    update({ ...state, tasks: toggleTask(state.tasks, Number(event.target.dataset.index)) });
  });
}
'''),
  sec(3, "localStorage.setItem(STORAGE_KEY, JSON.stringify(s))", '''
// Saves the whole dashboard state.
function saveState(s) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(s));
}
'''),
  sec(3, "parse inside try/catch; run each part through mergeSettings, validOrder, changeWater(…, 0) and an array check; defaultState() when nothing usable is saved", '''
// Loads the state, keeping only valid parts.
function loadState() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY));
    if (!saved || typeof saved !== "object") return defaultState();
    return {
      settings: mergeSettings(saved.settings, DEFAULT_SETTINGS),
      order: validOrder(saved.order, DEFAULT_ORDER),
      water: changeWater(Number(saved.water) || 0, 0),
      tasks: Array.isArray(saved.tasks) ? saved.tasks : SAMPLE_TASKS,
    };
  } catch (e) {
    return defaultState();
  }
}
''', ret="defaultState()"),
  sec(0, "", '''
const BUILDERS = { tasks: tasksWidget, water: waterWidget, quote: quoteWidget, hours: hoursWidget };

function update(next) {
  state = next;
  saveState(state);
  render();
}

function render() {
  renderSettings();
  renderDashboard();
}

let state = loadState();
render();
bindEvents();
'''),
 ],
 tests=[
  dict(stage=1, name="Task summary", kind="value", expr="[taskSummary(SAMPLE_TASKS), taskSummary([])]", expect=["2 of 5 done", "No tasks today"]),
  dict(stage=1, name="Quote of the day", kind="value", expr="[quoteFor(DAY_NUMBER, QUOTES), quoteFor(46, QUOTES)]", expect=["Small steps every day.", "Done is better than perfect."]),
  dict(stage=1, name="Bar sizes", kind="value", expr="[hoursBars(HOURS).map((b) => b.percent), hoursBars([])]", expect=[[60, 100, 50, 80, 20], []]),
  dict(stage=2, name="Toggling a widget returns a copy", kind="value", expr="[toggleWidget(DEFAULT_SETTINGS, 'hours').hours, DEFAULT_SETTINGS.hours]", expect=[True, False]),
  dict(stage=2, name="Visible widgets in order", kind="value", expr="visibleWidgets(DEFAULT_SETTINGS, DEFAULT_ORDER)", expect=["tasks", "water", "quote"]),
  dict(stage=2, name="Moving widgets", kind="value", expr="[moveWidget(DEFAULT_ORDER, 'quote', -1), moveWidget(DEFAULT_ORDER, 'tasks', -1), moveWidget(DEFAULT_ORDER, 'hours', 1), DEFAULT_ORDER[2]]", expect=[["tasks", "quote", "water", "hours"], ["tasks", "water", "quote", "hours"], ["tasks", "water", "quote", "hours"], "quote"]),
  dict(stage=2, name="Water limits and task ticks", kind="value", expr="[changeWater(0, -1), changeWater(12, 1), changeWater(3, 1), toggleTask(SAMPLE_TASKS, 1)[1].done, SAMPLE_TASKS[1].done]", expect=[0, 12, 4, True, False]),
  dict(stage=3, name="Only valid settings are kept", kind="value", expr="[mergeSettings({ tasks: false, hours: 'yes', extra: true }, DEFAULT_SETTINGS), mergeSettings(null, DEFAULT_SETTINGS)]", expect=[{"tasks": False, "water": True, "quote": True, "hours": False}, {"tasks": True, "water": True, "quote": True, "hours": False}]),
  dict(stage=3, name="Only a complete order is kept", kind="value", expr="[validOrder(['hours', 'tasks', 'water', 'quote'], DEFAULT_ORDER), validOrder(['tasks', 'x'], DEFAULT_ORDER), validOrder('tasks', DEFAULT_ORDER)]", expect=[["hours", "tasks", "water", "quote"], ["tasks", "water", "quote", "hours"], ["tasks", "water", "quote", "hours"]]),
 ],
 ui=[
  dict(stage=1, name="card() builds a labelled section", kind="check", code="const el = card('Test', document.createTextNode('x')); return el.matches('section.widget') && el.querySelector('h2').textContent === 'Test' && el.getAttribute('aria-labelledby') === el.querySelector('h2').id && el.textContent === 'Testx'", expectText="section.widget labelled by its h2"),
  dict(stage=1, name="The dashboard shows the widgets", kind="check", code="const first = document.querySelector('#widgets .widget'); return first && first.dataset.widget === 'tasks' && first.querySelector('.summary').textContent === '2 of 5 done' && document.querySelector('#widgets').textContent.includes('Small steps every day.') && document.querySelector('#water-count').textContent === '0 glasses'", expectText="tasks first, '2 of 5 done', quote, 0 glasses"),
  dict(stage=1, name="Focus hours bars", kind="check", code="const el = hoursWidget(); return el.querySelectorAll('.bar').length === 5 && el.querySelector('.bar').style.width === '60%'", expectText="5 bars, first 60%"),
  dict(stage=2, name="Hidden widgets are not drawn", kind="check", code="return [...document.querySelectorAll('#widgets .widget')].map((w) => w.dataset.widget).join() === 'tasks,water,quote' && document.querySelectorAll('#settings li').length === 4 && !document.querySelector('#show-hours').checked", expectText="tasks,water,quote"),
  dict(stage=2, name="Showing a widget", kind="check", code="document.querySelector('#show-hours').click(); return [...document.querySelectorAll('#widgets .widget')].map((w) => w.dataset.widget).join() === 'tasks,water,quote,hours' && document.querySelector('#show-hours').checked", expectText="hours added at the end"),
  dict(stage=2, name="Moving a widget up", kind="check", code="document.querySelector('[aria-label=\"Move Quote of the day up\"]').click(); return [...document.querySelectorAll('#widgets .widget')].map((w) => w.dataset.widget).join() === 'tasks,quote,water,hours'", expectText="tasks,quote,water,hours"),
  dict(stage=2, name="Water buttons", kind="check", code="const add = () => document.querySelector('[aria-label=\"Add a glass of water\"]').click(); add(); add(); const two = document.querySelector('#water-count').textContent; document.querySelector('[aria-label=\"Remove a glass of water\"]').click(); const one = document.querySelector('#water-count').textContent; add(); return two === '2 glasses' && one === '1 glass' && document.querySelector('#water-count').textContent === '2 glasses'", expectText="2 glasses, 1 glass, 2 glasses"),
  dict(stage=2, name="Ticking a task", kind="check", code="document.querySelectorAll('[data-widget=\"tasks\"] input[type=checkbox]')[1].click(); return document.querySelector('[data-widget=\"tasks\"] .summary').textContent === '3 of 5 done'", expectText="'3 of 5 done'"),
  dict(stage=3, name="The dashboard is saved", kind="check", code="const s = JSON.parse(localStorage.getItem('jspa-dashboard')); return s && s.settings.hours === true && s.order[1] === 'quote' && s.water === 2 && s.tasks.filter((t) => t.done).length === 3", expectText="settings, order, water and tasks saved"),
  dict(stage=3, name="Broken saved data is replaced by the defaults", kind="check", code="localStorage.setItem('jspa-dashboard', JSON.stringify({ settings: { tasks: 'no' }, order: ['x'], water: -4 })); const s = loadState(); localStorage.removeItem('jspa-dashboard'); return JSON.stringify(s) === JSON.stringify(defaultState())", expectText="defaultState()"),
 ],
 stages=[
  dict(n=1, slug="components", title="Widget components", lessons=["lesson-072", "lesson-071", "lesson-055"], goal="Build a reusable card() component and four widgets from it.", concepts=["component functions", "aria-labelledby", "inline styles from data", "separating data from presentation"],
       steps=["Discover the problem: four widgets share one frame.", "Implement taskSummary, quoteFor and hoursBars.", "Implement card(), the four widget functions and renderDashboard.", "Run the tests."]),
  dict(n=2, slug="settings", title="Settings and interaction", lessons=["lesson-073", "lesson-059", "lesson-060"], goal="Show, hide and reorder widgets, and make the widgets interactive.", concepts=["settings as state", "swapping array items", "delegation across re-rendered components"],
       steps=["Implement toggleWidget, visibleWidgets, moveWidget, changeWater and toggleTask.", "Implement renderSettings and bindEvents.", "Press Run App and rearrange the dashboard.", "Run the tests."]),
  dict(n=3, slug="persist", title="Persistence you can trust", lessons=["lesson-068", "lesson-069", "lesson-075"], goal="Save the dashboard and load only valid data.", concepts=["defensive loading", "merging with defaults", "maintainable structure"],
       steps=["Implement mergeSettings and validOrder.", "Implement saveState and loadState.", "Run all the tests.", "Try an extension: a new widget built with card()."]),
 ],
 troubleshooting=[("A widget's buttons stop working after a change.", "Every render builds new elements. Keep the listeners on #widgets and #settings, not on the buttons."), ("Two widgets have the same heading id.", "Give each card a unique id, for example with a counter."), ("Old saved data breaks the page.", "Merge saved settings with the defaults and check the order before using it.")],
 extensions=["Add a notes widget built with card().", "Let the user collapse a widget.", "Add a Reset dashboard button."],
 prompts=prompts("Personal Productivity Dashboard", "explain how card() makes the widgets reusable.", "check my loadState for saved data that could still break the page.", "add a new widget with card()."),
 sampleData={"dashboard.json": {"settings": {"tasks": True, "water": True, "quote": True, "hours": False}, "order": ["tasks", "water", "quote", "hours"], "water": 3}},
 demo="document.querySelector('#show-hours').click();",
)

# ---------------------------------------------------------------- Project 30 (capstone)
P30 = dict(
 number=30, level=3, appTitle="Personal Workspace Application", logicFile="workspace.js",
 logicIntro="workspace state and a tiny store. Pure functions plus createStore, which keeps the state in a closure and tells subscribers about changes.",
 appIntro="renders the tabs, panels, search and import/export from the store. You write this file.",
 summary="The Level 3 capstone: a personal workspace with notes, tasks and links in accessible tabs, a small store with subscribe, search across everything, persistence, and JSON export and import.",
 problem="Notes, to-dos and bookmarks usually live in three different places. The workspace keeps them in one application with one state object, a store that redraws the page whenever the state changes, keyboard-friendly tabs, search across everything and a way to back up and restore your data.",
 scope=SCOPE,
 requirements=["createStore(initial) returns getState, setState and subscribe (which returns an unsubscribe function); subscribers run only when the state really changes.", "Three tabs (Notes, Tasks, Links) follow the tabs pattern: aria-selected, tabindex, aria-controls, and arrow keys, Home and End.", "Add, delete and tick items; links must start with https://; show errors next to each form.", "A status line counts notes, open tasks and links.", "Search all items and jump to the right tab from a result.", "Save after every change; export to JSON and import it back, with clear errors for bad files."],
 userStories=["As a user, I want everything in one place.", "As a keyboard user, I want to switch tabs with the arrow keys.", "As a user, I want to back up my workspace and restore it."],
 acceptance=["The workspace starts with 2 notes, 1 open task and 1 link.", "ArrowRight on Tasks selects and focuses Links.", "'example.com' as a link is refused with 'Links must start with https://'.", "Importing '{bad' shows 'That file is not valid JSON.' and changes nothing."],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Tabs, panels with forms, search, import/export."}, {"name": "State and store", "file": "workspace.js", "role": "createStore, tab logic, items, search, export/import. Your work."}, {"name": "View and events", "file": "app.js", "role": "Renders from the store and turns events into new states. Your work."}],
 flow="Event → store.setState(addItem / removeItem / toggleTask / selectTab(state, …)) → subscribers: render() → renderTabs + renderPanels + renderResults + saveState",
 html='''
<main class="app wide">
  <h1>My Workspace</h1>
  <p id="status" role="status" class="muted"></p>
  <div class="field"><label for="search">Search everything</label><input id="search" type="search" autocomplete="off"></div>
  <ul id="results" class="list" aria-label="Search results"></ul>
  <div role="tablist" aria-label="Workspace" id="tablist" class="row">
    <button type="button" role="tab" id="tab-notes" aria-controls="panel-notes">Notes</button>
    <button type="button" role="tab" id="tab-tasks" aria-controls="panel-tasks">Tasks</button>
    <button type="button" role="tab" id="tab-links" aria-controls="panel-links">Links</button>
  </div>
  <div id="panels">
    <section role="tabpanel" id="panel-notes" aria-labelledby="tab-notes">
      <form data-kind="notes" class="row" novalidate><div class="field" style="flex:1"><label for="notes-input">New note</label><input id="notes-input" autocomplete="off" aria-describedby="notes-error"></div><button type="submit">Add note</button></form>
      <p id="notes-error" class="error" role="alert"></p>
      <ul id="notes-list" class="list"></ul>
    </section>
    <section role="tabpanel" id="panel-tasks" aria-labelledby="tab-tasks">
      <form data-kind="tasks" class="row" novalidate><div class="field" style="flex:1"><label for="tasks-input">New task</label><input id="tasks-input" autocomplete="off" aria-describedby="tasks-error"></div><button type="submit">Add task</button></form>
      <p id="tasks-error" class="error" role="alert"></p>
      <ul id="tasks-list" class="list"></ul>
    </section>
    <section role="tabpanel" id="panel-links" aria-labelledby="tab-links">
      <form data-kind="links" class="row" novalidate><div class="field" style="flex:1"><label for="links-input">New link (https://…)</label><input id="links-input" autocomplete="off" aria-describedby="links-error"></div><button type="submit">Add link</button></form>
      <p id="links-error" class="error" role="alert"></p>
      <ul id="links-list" class="list"></ul>
    </section>
  </div>
  <h2>Back up</h2>
  <div class="field"><label for="io-box">Workspace JSON</label><textarea id="io-box" rows="5"></textarea></div>
  <div class="row"><button type="button" id="export" class="secondary">Export to the box</button><button type="button" id="import" class="secondary">Import from the box</button></div>
  <p id="io-msg" role="status" class="small"></p>
</main>
''',
 css=".app.wide { max-width: 860px; }\n[role=\"tab\"] { background: #e7ebf3; color: #1b1f2a; border-radius: 8px 8px 0 0; }\n[role=\"tab\"][aria-selected=\"true\"] { background: #2f5bd3; color: #fff; }\n[role=\"tabpanel\"] { border: 1px solid #dde2ea; border-radius: 0 8px 8px 8px; padding: 10px; }\n.done-text { text-decoration: line-through; color: #5b6475; }\ntextarea { width: 100%; box-sizing: border-box; font-family: ui-monospace, monospace; font-size: .85rem; }",
 logic=[
  sec(0, "", '''
const TABS = ["notes", "tasks", "links"];
const LABELS = { notes: "Notes", tasks: "Tasks", links: "Links" };
// Fictional sample workspace. nextId gives every item a unique id across all three lists.
const SAMPLE_STATE = {
  tab: "notes",
  nextId: 6,
  notes: [{ id: 1, text: "Ideas for the newsletter" }, { id: 2, text: "Gift list: books, tea" }],
  tasks: [{ id: 3, text: "Renew library card", done: false }, { id: 4, text: "Back up photos", done: true }],
  links: [{ id: 5, text: "https://developer.mozilla.org" }],
};

const plural = (n, word) => n + " " + word + (n === 1 ? "" : "s");
'''),
  sec(1, "keep state in a closure and a Set of listeners; setState ignores the same object, otherwise stores it and calls every listener; subscribe returns a function that removes the listener", '''
// A tiny store: one state object, change notifications.
function createStore(initial) {
  let state = initial;
  const listeners = new Set();
  return {
    getState() {
      return state;
    },
    setState(next) {
      if (next === state) return;
      state = next;
      for (const fn of listeners) fn(state);
    },
    subscribe(fn) {
      listeners.add(fn);
      return () => listeners.delete(fn);
    },
  };
}
''', ret="{ getState: () => initial, setState() {}, subscribe() { return () => {}; } }"),
  sec(1, "a copy with tab set, or the same state when the tab is not in TABS or already selected", '''
// Selects a tab.
function selectTab(state, tab) {
  if (!TABS.includes(tab) || state.tab === tab) return state;
  return { ...state, tab };
}
''', ret="state"),
  sec(1, "ArrowRight / ArrowLeft move and wrap around, Home is the first tab, End the last; any other key keeps the tab", '''
// The tab a key press leads to.
function nextTab(tab, key) {
  const i = TABS.indexOf(tab);
  if (key === "ArrowRight") return TABS[(i + 1) % TABS.length];
  if (key === "ArrowLeft") return TABS[(i - 1 + TABS.length) % TABS.length];
  if (key === "Home") return TABS[0];
  if (key === "End") return TABS[TABS.length - 1];
  return tab;
}
''', ret="tab"),
  sec(2, "trim; empty → error 'Enter some text.'; a link not starting with https:// → error; otherwise { state: new state with the item (id nextId) and nextId + 1, error: null }. On error return the same state", '''
// Adds a note, task or link. Returns { state, error }.
function addItem(state, kind, text) {
  const clean = text.trim();
  if (clean === "") return { state, error: "Enter some text." };
  if (kind === "links" && !clean.startsWith("https://")) return { state, error: "Links must start with https://" };
  const item = kind === "tasks" ? { id: state.nextId, text: clean, done: false } : { id: state.nextId, text: clean };
  return { state: { ...state, [kind]: [...state[kind], item], nextId: state.nextId + 1 }, error: null };
}
''', ret='{ state, error: "Not written yet." }'),
  sec(2, "a copy of state without that item", '''
// Removes an item from one list.
function removeItem(state, kind, id) {
  return { ...state, [kind]: state[kind].filter((item) => item.id !== id) };
}
''', ret="state"),
  sec(2, "a copy of state where that task's done is flipped", '''
// Ticks or unticks a task.
function toggleTask(state, id) {
  return { ...state, tasks: state.tasks.map((t) => (t.id === id ? { ...t, done: !t.done } : t)) };
}
''', ret="state"),
  sec(2, "'n notes, n open tasks, n links' using plural()", '''
// The status line.
function summary(state) {
  const open = state.tasks.filter((t) => !t.done).length;
  return plural(state.notes.length, "note") + ", " + plural(open, "open task") + ", " + plural(state.links.length, "link");
}
''', ret='""'),
  sec(3, "empty query → []; otherwise every item in TABS order whose text includes the query, ignoring capitals, as { kind, id, text }", '''
// Searches all three lists.
function search(state, query) {
  const q = query.trim().toLowerCase();
  if (q === "") return [];
  return TABS.flatMap((kind) => state[kind].filter((item) => item.text.toLowerCase().includes(q)).map((item) => ({ kind, id: item.id, text: item.text })));
}
''', ret="[]"),
  sec(4, "JSON.stringify({ version: 1, notes, tasks, links }, null, 2)", '''
// The workspace as a JSON backup.
function exportData(state) {
  return JSON.stringify({ version: 1, notes: state.notes, tasks: state.tasks, links: state.links }, null, 2);
}
''', ret='""'),
  sec(4, "parse in try/catch (error: not valid JSON); require version 1 and three arrays (error: not a workspace export); return { ok: true, data } where data is a full state with tab 'notes' and nextId = highest id + 1", '''
// Reads a JSON backup. Returns { ok: true, data } or { ok: false, error }.
function importData(text) {
  let parsed;
  try {
    parsed = JSON.parse(text);
  } catch (e) {
    return { ok: false, error: "That file is not valid JSON." };
  }
  if (!parsed || parsed.version !== 1 || !TABS.every((k) => Array.isArray(parsed[k]))) {
    return { ok: false, error: "That file is not a workspace export." };
  }
  const ids = TABS.flatMap((k) => parsed[k].map((item) => item.id));
  const data = { tab: "notes", nextId: Math.max(0, ...ids) + 1, notes: parsed.notes, tasks: parsed.tasks, links: parsed.links };
  return { ok: true, data };
}
''', ret='{ ok: false, error: "Not written yet." }'),
 ],
 app=[
  sec(0, "", '''
const STORAGE_KEY = "jspa-workspace";
const $ = (id) => document.querySelector("#" + id);
'''),
  sec(1, "for each tab set aria-selected and tabindex (0 for the selected tab, -1 for the others) and hide every panel except the selected one", '''
// Draws the tab states.
function renderTabs(state) {
  for (const kind of TABS) {
    const selected = state.tab === kind;
    $("tab-" + kind).setAttribute("aria-selected", String(selected));
    $("tab-" + kind).tabIndex = selected ? 0 : -1;
    $("panel-" + kind).hidden = !selected;
  }
}
'''),
  sec(1, "click on a tab → setState(selectTab); keydown on #tablist → nextTab, preventDefault, setState and focus the new tab", '''
// Connects the tabs: clicks and the arrow keys.
function bindTabs() {
  $("tablist").addEventListener("click", (event) => {
    const tab = event.target.closest("[role=tab]");
    if (tab) store.setState(selectTab(store.getState(), tab.id.replace("tab-", "")));
  });
  $("tablist").addEventListener("keydown", (event) => {
    const current = store.getState().tab;
    const next = nextTab(current, event.key);
    if (next === current && !["Home", "End"].includes(event.key)) return;
    event.preventDefault();
    store.setState(selectTab(store.getState(), next));
    $("tab-" + next).focus();
  });
}
'''),
  sec(2, "rebuild #notes-list, #tasks-list and #links-list (tasks get a checkbox, links an <a>, all a Delete button with data-kind, data-id and aria-label 'Delete text'); set #status to summary(state)", '''
// Draws the three lists and the status line.
function renderPanels(state) {
  for (const kind of TABS) {
    $(kind + "-list").replaceChildren(...state[kind].map((item) => {
      const li = document.createElement("li");
      let content;
      if (kind === "tasks") {
        content = document.createElement("label");
        const box = document.createElement("input");
        box.type = "checkbox";
        box.checked = item.done;
        box.dataset.id = item.id;
        const span = document.createElement("span");
        span.textContent = " " + item.text;
        span.classList.toggle("done-text", item.done);
        content.append(box, span);
      } else if (kind === "links") {
        content = document.createElement("a");
        content.href = item.text;
        content.target = "_blank";
        content.rel = "noopener";
        content.textContent = item.text;
      } else {
        content = document.createElement("span");
        content.textContent = item.text;
      }
      const del = document.createElement("button");
      del.type = "button";
      del.className = "secondary";
      del.dataset.kind = kind;
      del.dataset.id = item.id;
      del.textContent = "Delete";
      del.setAttribute("aria-label", "Delete " + item.text);
      li.append(content, del);
      return li;
    }));
  }
  $("status").textContent = summary(state);
}
'''),
  sec(2, "delegated listeners on #panels: submit (addItem; show error + aria-invalid or clear and setState), click on Delete (removeItem) and change on a task checkbox (toggleTask)", '''
// Connects the forms and lists in all panels.
function bindPanels() {
  $("panels").addEventListener("submit", (event) => {
    event.preventDefault();
    const kind = event.target.dataset.kind;
    const input = $(kind + "-input");
    const r = addItem(store.getState(), kind, input.value);
    $(kind + "-error").textContent = r.error || "";
    input.setAttribute("aria-invalid", String(Boolean(r.error)));
    if (r.error) return;
    input.value = "";
    store.setState(r.state);
  });
  $("panels").addEventListener("click", (event) => {
    const b = event.target.closest("button[data-kind]");
    if (b) store.setState(removeItem(store.getState(), b.dataset.kind, Number(b.dataset.id)));
  });
  $("panels").addEventListener("change", (event) => {
    if (event.target.matches("input[type=checkbox]")) store.setState(toggleTask(store.getState(), Number(event.target.dataset.id)));
  });
}
'''),
  sec(3, "for the #search value: nothing when empty, 'No matches.' when nothing matches, otherwise one <li> per result with a button (data-kind) reading 'Label: text'", '''
// Draws the search results.
function renderResults(state) {
  const query = $("search").value;
  const found = search(state, query);
  const items = found.map((r) => {
    const li = document.createElement("li");
    const b = document.createElement("button");
    b.type = "button";
    b.className = "secondary";
    b.dataset.kind = r.kind;
    b.textContent = LABELS[r.kind] + ": " + r.text;
    li.append(b);
    return li;
  });
  if (query.trim() !== "" && items.length === 0) {
    const li = document.createElement("li");
    li.textContent = "No matches.";
    items.push(li);
  }
  $("results").replaceChildren(...items);
}
'''),
  sec(3, "input on #search → renderResults; click on a result button → setState(selectTab(…, kind))", '''
// Connects the search box and the result buttons.
function bindSearch() {
  $("search").addEventListener("input", () => renderResults(store.getState()));
  $("results").addEventListener("click", (event) => {
    const b = event.target.closest("button[data-kind]");
    if (b) store.setState(selectTab(store.getState(), b.dataset.kind));
  });
}
'''),
  sec(4, "localStorage.setItem(STORAGE_KEY, exportData(state))", '''
// Saves the workspace in the export format.
function saveState(state) {
  localStorage.setItem(STORAGE_KEY, exportData(state));
}
'''),
  sec(4, "importData(localStorage.getItem(STORAGE_KEY)); its data when ok, otherwise SAMPLE_STATE", '''
// Loads the workspace, or the sample when nothing valid is saved.
function loadState() {
  const r = importData(localStorage.getItem(STORAGE_KEY));
  return r.ok ? r.data : SAMPLE_STATE;
}
''', ret="SAMPLE_STATE"),
  sec(4, "#export fills #io-box with exportData and says 'Exported n items.'; #import runs importData on the box and either shows the error or setState(data) and says 'Imported n items.'", '''
// Connects export and import.
function bindBackup() {
  const count = (s) => plural(s.notes.length + s.tasks.length + s.links.length, "item");
  $("export").addEventListener("click", () => {
    $("io-box").value = exportData(store.getState());
    $("io-msg").textContent = "Exported " + count(store.getState()) + ".";
  });
  $("import").addEventListener("click", () => {
    const r = importData($("io-box").value);
    if (!r.ok) {
      $("io-msg").textContent = r.error;
      return;
    }
    store.setState(r.data);
    $("io-msg").textContent = "Imported " + count(r.data) + ".";
  });
}
'''),
  sec(0, "", '''
function render(state) {
  renderTabs(state);
  renderPanels(state);
  renderResults(state);
  saveState(state);
}

const store = createStore(loadState());
store.subscribe(render);
render(store.getState());
bindTabs();
bindPanels();
bindSearch();
bindBackup();
'''),
 ],
 tests=[
  dict(stage=1, name="The store notifies subscribers", kind="value", expr="(() => { const s = createStore({ n: 1 }); const seen = []; const off = s.subscribe((st) => seen.push(st.n)); s.setState({ n: 2 }); s.setState(s.getState()); off(); s.setState({ n: 3 }); return [seen, s.getState().n]; })()", expect=[[2], 3]),
  dict(stage=1, name="Selecting tabs", kind="value", expr="[selectTab(SAMPLE_STATE, 'tasks').tab, selectTab(SAMPLE_STATE, 'zzz') === SAMPLE_STATE, SAMPLE_STATE.tab]", expect=["tasks", True, "notes"]),
  dict(stage=1, name="Keyboard movement between tabs", kind="value", expr="[nextTab('links', 'ArrowRight'), nextTab('notes', 'ArrowLeft'), nextTab('tasks', 'Home'), nextTab('notes', 'End'), nextTab('notes', 'a')]", expect=["notes", "links", "notes", "links", "notes"]),
  dict(stage=2, name="Adding items", kind="value", expr="(() => { const r = addItem(SAMPLE_STATE, 'tasks', ' Water plants '); return [r.error, r.state.tasks.at(-1), r.state.nextId, addItem(SAMPLE_STATE, 'notes', 'Hi').state.notes.at(-1)]; })()", expect=[None, {"id": 6, "text": "Water plants", "done": False}, 7, {"id": 6, "text": "Hi"}]),
  dict(stage=2, name="Invalid items are refused", kind="value", expr="[addItem(SAMPLE_STATE, 'notes', '  ').error, addItem(SAMPLE_STATE, 'links', 'example.com').error, addItem(SAMPLE_STATE, 'links', 'example.com').state === SAMPLE_STATE]", expect=["Enter some text.", "Links must start with https://", True]),
  dict(stage=2, name="Removing and ticking", kind="value", expr="[removeItem(SAMPLE_STATE, 'notes', 1).notes.map((n) => n.id), toggleTask(SAMPLE_STATE, 3).tasks[0].done, SAMPLE_STATE.tasks[0].done]", expect=[[2], True, False]),
  dict(stage=2, name="Status line", kind="value", expr="[summary(SAMPLE_STATE), summary({ notes: [], tasks: [], links: [] })]", expect=["2 notes, 1 open task, 1 link", "0 notes, 0 open tasks, 0 links"]),
  dict(stage=3, name="Searching everything", kind="value", expr="[search(SAMPLE_STATE, 'BOOK'), search(SAMPLE_STATE, 'mozilla'), search(SAMPLE_STATE, '  ')]", expect=[[{"kind": "notes", "id": 2, "text": "Gift list: books, tea"}], [{"kind": "links", "id": 5, "text": "https://developer.mozilla.org"}], []]),
  dict(stage=3, name="Results come in tab order", kind="value", expr="search(SAMPLE_STATE, 'e').map((r) => r.kind + r.id)", expect=["notes1", "notes2", "tasks3", "links5"]),
  dict(stage=4, name="Export format", kind="value", expr="(() => { const d = JSON.parse(exportData(SAMPLE_STATE)); return [Object.keys(d), d.version, d.tasks.length]; })()", expect=[["version", "notes", "tasks", "links"], 1, 2]),
  dict(stage=4, name="Importing an export", kind="value", expr="(() => { const r = importData(exportData(SAMPLE_STATE)); return [r.ok, r.data.nextId, r.data.tab, r.data.links[0].text]; })()", expect=[True, 6, "notes", "https://developer.mozilla.org"]),
  dict(stage=4, name="Bad files are refused", kind="value", expr="[importData('{bad').error, importData('{\"version\":1,\"notes\":\"x\"}').error, importData(null).ok]", expect=["That file is not valid JSON.", "That file is not a workspace export.", False]),
 ],
 ui=[
  dict(stage=1, name="Tabs follow the tabs pattern", kind="check", code="const t = (k) => document.querySelector('#tab-' + k); return t('notes').getAttribute('aria-selected') === 'true' && t('notes').tabIndex === 0 && t('tasks').tabIndex === -1 && t('tasks').getAttribute('aria-selected') === 'false' && !document.querySelector('#panel-notes').hidden && document.querySelector('#panel-tasks').hidden", expectText="Notes selected, others tabindex -1 and hidden"),
  dict(stage=1, name="Clicking a tab", kind="check", code="document.querySelector('#tab-tasks').click(); return document.querySelector('#tab-tasks').getAttribute('aria-selected') === 'true' && !document.querySelector('#panel-tasks').hidden && document.querySelector('#panel-notes').hidden", expectText="Tasks selected and shown"),
  dict(stage=1, name="Arrow keys, Home and End", kind="check", code="const key = (el, k) => el.dispatchEvent(new KeyboardEvent('keydown', { key: k, bubbles: true, cancelable: true })); key(document.querySelector('#tab-tasks'), 'ArrowRight'); const right = document.querySelector('#tab-links').getAttribute('aria-selected') === 'true' && document.activeElement === document.querySelector('#tab-links'); key(document.querySelector('#tab-links'), 'Home'); return right && document.querySelector('#tab-notes').getAttribute('aria-selected') === 'true' && document.activeElement === document.querySelector('#tab-notes')", expectText="Links, then Notes, focused"),
  dict(stage=2, name="Panels list the items", kind="check", code="return document.querySelectorAll('#notes-list li').length === 2 && document.querySelectorAll('#tasks-list li').length === 2 && document.querySelector('#links-list a').getAttribute('href') === 'https://developer.mozilla.org' && document.querySelector('#status').textContent === '2 notes, 1 open task, 1 link'", expectText="2 / 2 / 1 items and the status line"),
  dict(stage=2, name="Adding a task", kind="check", code="document.querySelector('#tasks-input').value = 'Water plants'; document.querySelector('form[data-kind=\"tasks\"]').requestSubmit(); return document.querySelectorAll('#tasks-list li').length === 3 && document.querySelector('#status').textContent === '2 notes, 2 open tasks, 1 link' && document.querySelector('#tasks-input').value === ''", expectText="3 tasks, '2 open tasks'"),
  dict(stage=2, name="A bad link is refused", kind="check", code="document.querySelector('#links-input').value = 'example.com'; document.querySelector('form[data-kind=\"links\"]').requestSubmit(); return document.querySelector('#links-error').textContent === 'Links must start with https://' && document.querySelector('#links-input').getAttribute('aria-invalid') === 'true' && document.querySelectorAll('#links-list li').length === 1", expectText="error shown, still 1 link"),
  dict(stage=2, name="Ticking and deleting", kind="check", code="document.querySelector('#tasks-list input[type=checkbox]').click(); const ticked = document.querySelector('#status').textContent; document.querySelector('[aria-label=\"Delete Gift list: books, tea\"]').click(); return ticked === '2 notes, 1 open task, 1 link' && document.querySelector('#status').textContent === '1 note, 1 open task, 1 link'", expectText="'1 open task', then '1 note'"),
  dict(stage=3, name="Searching", kind="check", code="const s = document.querySelector('#search'); s.value = 'up'; s.dispatchEvent(new Event('input')); const items = document.querySelectorAll('#results li'); return items.length === 1 && items[0].textContent === 'Tasks: Back up photos'", expectText="'Tasks: Back up photos'"),
  dict(stage=3, name="A result opens its tab", kind="check", code="document.querySelector('#results button').click(); return document.querySelector('#tab-tasks').getAttribute('aria-selected') === 'true' && !document.querySelector('#panel-tasks').hidden", expectText="Tasks tab selected"),
  dict(stage=3, name="No matches", kind="check", code="const s = document.querySelector('#search'); s.value = 'zzz'; s.dispatchEvent(new Event('input')); return document.querySelector('#results').textContent === 'No matches.'", expectText="'No matches.'"),
  dict(stage=4, name="The workspace is saved", kind="check", code="const s = JSON.parse(localStorage.getItem('jspa-workspace')); return s && s.version === 1 && s.notes.length === 1 && s.tasks.length === 3 && s.links.length === 1", expectText="1 note, 3 tasks, 1 link saved"),
  dict(stage=4, name="Export", kind="check", code="document.querySelector('#export').click(); const d = JSON.parse(document.querySelector('#io-box').value); return d.version === 1 && d.tasks.length === 3 && document.querySelector('#io-msg').textContent === 'Exported 5 items.'", expectText="'Exported 5 items.'"),
  dict(stage=4, name="Import", kind="check", code="document.querySelector('#io-box').value = JSON.stringify({ version: 1, notes: [{ id: 1, text: 'Imported note' }], tasks: [], links: [] }); document.querySelector('#import').click(); return document.querySelector('#status').textContent === '1 note, 0 open tasks, 0 links' && document.querySelector('#io-msg').textContent === 'Imported 1 item.' && document.querySelector('#notes-list').textContent.includes('Imported note')", expectText="'Imported 1 item.'"),
  dict(stage=4, name="A bad import changes nothing", kind="check", code="document.querySelector('#io-box').value = '{bad'; document.querySelector('#import').click(); return document.querySelector('#io-msg').textContent === 'That file is not valid JSON.' && document.querySelector('#status').textContent === '1 note, 0 open tasks, 0 links'", expectText="error, status unchanged"),
  dict(stage=4, name="Broken saved data falls back to the sample", kind="check", code="localStorage.setItem('jspa-workspace', '[]'); const ok = loadState() === SAMPLE_STATE; localStorage.removeItem('jspa-workspace'); return ok", expectText="SAMPLE_STATE"),
 ],
 stages=[
  dict(n=1, slug="store-and-tabs", title="The store and accessible tabs", lessons=["lesson-066", "lesson-072", "lesson-058"], goal="Create a store with subscribe and drive keyboard-friendly tabs from it.", concepts=["closures", "the observer pattern", "the ARIA tabs pattern", "roving tabindex"],
       steps=["Discover the problem: three kinds of data, one state.", "Implement createStore, selectTab and nextTab.", "Implement renderTabs and bindTabs.", "Run the tests, then try the tabs with the arrow keys."]),
  dict(n=2, slug="items", title="Notes, tasks and links", lessons=["lesson-064", "lesson-065", "lesson-073"], goal="Add, tick and delete items in every tab with clear errors.", concepts=["computed property names", "validation messages", "one delegated listener for three forms"],
       steps=["Implement addItem, removeItem, toggleTask and summary.", "Implement renderPanels and bindPanels.", "Press Run App and fill the workspace.", "Run the tests."]),
  dict(n=3, slug="search", title="Search across everything", lessons=["lesson-074", "lesson-061", "lesson-067"], goal="Search every list and jump to the right tab.", concepts=["flatMap", "input events", "results that change state"],
       steps=["Implement search.", "Implement renderResults and bindSearch.", "Run the tests."]),
  dict(n=4, slug="persist-and-backup", title="Persistence, export and import", lessons=["lesson-068", "lesson-069", "lesson-075"], goal="Save the workspace and back it up as JSON.", concepts=["one format for storage and backups", "defensive parsing", "acceptance tests", "maintainable structure"],
       steps=["Implement exportData and importData.", "Implement saveState, loadState and bindBackup.", "Run all the tests.", "Download the project, export your workspace and import it in another browser."]),
 ],
 troubleshooting=[("The page does not update after a change.", "Change the state only with store.setState and subscribe render to the store."), ("Arrow keys scroll the page.", "Call event.preventDefault() in the tablist keydown listener."), ("Tab moves focus to every tab button.", "Only the selected tab has tabindex 0; the others have -1, so Tab goes into the panel."), ("Import works but new items get duplicate ids.", "Set nextId to the highest imported id + 1.")],
 extensions=["Edit an item in place.", "Download the export as a file with a Blob and an <a download> link.", "Add an undo button by keeping the previous states in the store."],
 prompts=prompts("Personal Workspace Application", "explain how createStore keeps its state private with a closure.", "review my tabs against the ARIA tabs pattern.", "add undo to the store."),
 sampleData={"workspace.json": {"version": 1, "notes": [{"id": 1, "text": "Ideas for the newsletter"}], "tasks": [{"id": 2, "text": "Back up photos", "done": True}], "links": [{"id": 3, "text": "https://developer.mozilla.org"}]}},
 demo="document.querySelector('#tab-tasks').click();",
)

PROJECTS = [P26, P27, P28, P29, P30]
