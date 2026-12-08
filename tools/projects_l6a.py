"""Level 6 projects 51–55: complete applications organised in layers (models, services, an event bus,
strategies), with app.js as a thin view. Built with project_kit."""
import json as _json
from project_kit import sec, prompts

SCOPE6 = "Level 6 is application mastery. The logic file is organised the way larger applications are (models, services, an event bus or strategies) and never touches the page; app.js is a thin view that renders state and forwards events. All data is fictional and saved in localStorage (memory-only in the website's preview)."

COURSES = [
  {"id": "js-basics", "title": "JavaScript Basics", "lessons": [{"id": "vars", "title": "Variables", "minutes": 10}, {"id": "funcs", "title": "Functions", "minutes": 15}, {"id": "arrays", "title": "Arrays", "minutes": 20}],
   "quiz": [{"id": "q1", "text": "Which keyword declares a constant?", "options": ["let", "const", "var"], "answer": 1}, {"id": "q2", "text": "What does [1, 2, 3].length return?", "options": ["2", "3", "4"], "answer": 1}, {"id": "q3", "text": "Which method adds to the end of an array?", "options": ["push", "shift", "pop"], "answer": 0}]},
  {"id": "web-a11y", "title": "Accessible Interfaces", "lessons": [{"id": "labels", "title": "Labels and names", "minutes": 12}, {"id": "focus", "title": "Focus order", "minutes": 18}],
   "quiz": [{"id": "q1", "text": "Which attribute names a control that has no visible text?", "options": ["aria-label", "title", "alt"], "answer": 0}, {"id": "q2", "text": "Which key moves focus forward?", "options": ["Enter", "Tab", "Escape"], "answer": 1}]},
]

# ---------------------------------------------------------------- Project 51
P51 = dict(
 number=51, level=6, appTitle="Personal Learning Management System", logicFile="lms.js",
 logicIntro="a learning management service: an event bus, progress rules, quiz grading and an LMS service that announces every change as an event.",
 appIntro="renders course cards, the course page, the quiz, notifications and the certificate, and listens to the LMS's events. You write this file.",
 summary="A personal learning platform: enrol in courses, complete lessons, take a graded quiz and earn a certificate. An LMS service owns the rules and announces events (enrolled, lesson completed, quiz graded, course completed) that the page listens to.",
 problem="Learning platforms look like lists of lessons, but the interesting part is the rules: a course is complete only when every lesson is done and the quiz is passed, progress and time left must always agree, and many parts of the page (cards, notifications, certificate, storage) must react to the same change. An event bus lets the service announce changes once and every part of the page subscribe.",
 scope=SCOPE6,
 requirements=["Two fictional courses with lessons (minutes) and a quiz.", "Progress per course: lessons done, percent and minutes left, shown as an accessible progress bar.", "Lessons can only be completed after enrolling; completing twice changes nothing.", "Quizzes are graded with the wrong questions listed; 70% passes; the best score is kept.", "A course is complete when every lesson is done and the quiz is passed; course:completed is emitted exactly once.", "Notifications, the overview line, the certificate and storage all react to the LMS's events."],
 userStories=["As a learner, I want to see how much is left in each course.", "As a learner, I want a certificate when I finish.", "As a developer, I want new features to subscribe to events instead of changing the service."],
 acceptance=["Completing Variables shows 'Completed Variables (33%)' and '1 of 3 lessons · 35 min left'.", "A quiz with one right answer shows 'Quiz: 1 of 3 (33%). Not passed yet. Review q2, q3.'", "Finishing every lesson and passing the quiz shows the certificate for Dana Lee."],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Cards, course page, quiz, notices, certificate."}, {"name": "Domain and service", "file": "lms.js", "role": "createBus, completeLesson, courseProgress, gradeQuiz, isComplete, createLms, nextLesson, certificate, overview. Your work."}, {"name": "View", "file": "app.js", "role": "Renders state and subscribes to events. Your work."}],
 flow="Click → lms.complete(course, lesson) → state changes → bus.emit('lesson:completed') → notices + cards + storage · last step → bus.emit('course:completed') → certificate",
 html='''
<main class="app wide">
  <h1>Learning Hub</h1>
  <div class="field"><label for="learner">Your name (for certificates)</label><input id="learner" value="Dana Lee" autocomplete="name"></div>
  <p id="overview" role="status"></p>
  <div id="courses" class="cards"></div>
  <section id="detail" hidden aria-labelledby="detail-title">
    <h2 id="detail-title"></h2>
    <p id="next-up" class="muted"></p>
    <ol id="lessons" class="list"></ol>
    <h3>Quiz</h3>
    <form id="quiz" novalidate></form>
    <p id="quiz-result" role="status"></p>
  </section>
  <div id="certificate" class="certificate" hidden tabindex="-1"></div>
  <h2>Notifications</h2>
  <ul id="notices" aria-live="polite"></ul>
</main>
''',
 css=".app.wide { max-width: 860px; }\n.cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 12px; }\n.card { border: 1px solid #dde2ea; border-radius: 12px; padding: 12px; background: #fff; }\n.card h2 { font-size: 1.05rem; margin: 0 0 4px; }\n.bar { height: 10px; background: #e7ebf3; border-radius: 99px; overflow: hidden; margin: 6px 0; }\n.bar > span { display: block; height: 100%; background: #1f7a3a; }\nfieldset { border: 1px solid #dde2ea; border-radius: 8px; margin: 0 0 8px; }\n.certificate { border: 3px double #a05a00; border-radius: 12px; padding: 16px; margin: 12px 0; text-align: center; font-size: 1.1rem; background: #fffaf0; }",
 logic=[
  sec(0, "", '''
// Fictional courses.
const COURSES = %s;
const PASS_MARK = 70;
const emptyState = () => ({ enrolled: [], done: {}, quiz: {} });
''' % _json.dumps(COURSES, indent=2)),
  sec(1, "a Map of event name → Set of handlers; on returns an unsubscribe function; emit calls every handler with the payload", r'''
// A publish/subscribe event bus.
function createBus() {
  const handlers = new Map();
  return {
    on(name, fn) {
      if (!handlers.has(name)) handlers.set(name, new Set());
      handlers.get(name).add(fn);
      return () => handlers.get(name).delete(fn);
    },
    emit(name, payload) {
      for (const fn of [...(handlers.get(name) || [])]) fn(payload);
    },
  };
}
''', ret="{ on: () => () => {}, emit: () => {} }"),
  sec(1, "throw Error('Enroll in the course first.') when not enrolled; return the same state when already done; otherwise a new state with the lesson added", r'''
// Marks a lesson done (pure).
function completeLesson(state, courseId, lessonId) {
  if (!state.enrolled.includes(courseId)) throw new Error("Enroll in the course first.");
  const done = state.done[courseId] || [];
  if (done.includes(lessonId)) return state;
  return { ...state, done: { ...state.done, [courseId]: [...done, lessonId] } };
}
''', ret="state"),
  sec(1, "{ done, total, percent (rounded), minutesLeft } from the course's lessons and state.done", r'''
// Progress through one course.
function courseProgress(course, state) {
  const done = state.done[course.id] || [];
  const finished = course.lessons.filter((l) => done.includes(l.id));
  const minutesLeft = course.lessons.filter((l) => !done.includes(l.id)).reduce((s, l) => s + l.minutes, 0);
  return { done: finished.length, total: course.lessons.length, percent: Math.round((finished.length / course.lessons.length) * 100), minutesLeft };
}
''', ret="{ done: 0, total: course.lessons.length, percent: 0, minutesLeft: 0 }"),
  sec(2, "count answers[q.id] === q.answer; percent rounded; passed when percent >= PASS_MARK; wrong = ids of the others", r'''
// Grades a quiz. answers: { questionId: chosen option index }.
function gradeQuiz(quiz, answers) {
  const wrong = quiz.filter((q) => answers[q.id] !== q.answer).map((q) => q.id);
  const correct = quiz.length - wrong.length;
  const percent = Math.round((correct / quiz.length) * 100);
  return { correct, total: quiz.length, percent, passed: percent >= PASS_MARK, wrong };
}
''', ret="{ correct: 0, total: quiz.length, percent: 0, passed: false, wrong: [] }"),
  sec(2, "every lesson done and the best quiz score >= PASS_MARK", r'''
// Is the course finished?
function isComplete(course, state) {
  return courseProgress(course, state).done === course.lessons.length && (state.quiz[course.id] || 0) >= PASS_MARK;
}
''', ret="false"),
  sec(2, "keep the state in a closure; enroll, complete and submitQuiz update it and emit 'enrolled', 'lesson:completed' { courseId, lessonId, title, percent }, 'quiz:graded' { courseId, ...grade }; emit 'course:completed' once when an action finishes the course", r'''
// The LMS service: owns the state and announces every change on the bus.
function createLms({ courses, bus, state = emptyState() }) {
  let s = state;
  const find = (id) => {
    const c = courses.find((x) => x.id === id);
    if (!c) throw new Error("No course " + id);
    return c;
  };
  const finishing = (course, before) => {
    if (!before && isComplete(course, s)) bus.emit("course:completed", { courseId: course.id, title: course.title });
  };
  return {
    get state() {
      return s;
    },
    enroll(id) {
      const c = find(id);
      if (s.enrolled.includes(id)) return false;
      s = { ...s, enrolled: [...s.enrolled, id] };
      bus.emit("enrolled", { courseId: id, title: c.title });
      return true;
    },
    complete(id, lessonId) {
      const c = find(id);
      const before = isComplete(c, s);
      const next = completeLesson(s, id, lessonId);
      if (next === s) return false;
      s = next;
      bus.emit("lesson:completed", { courseId: id, lessonId, title: c.lessons.find((l) => l.id === lessonId).title, percent: courseProgress(c, s).percent });
      finishing(c, before);
      return true;
    },
    submitQuiz(id, answers) {
      const c = find(id);
      const before = isComplete(c, s);
      const grade = gradeQuiz(c.quiz, answers);
      s = { ...s, quiz: { ...s.quiz, [id]: Math.max(grade.percent, s.quiz[id] || 0) } };
      bus.emit("quiz:graded", { courseId: id, ...grade });
      finishing(c, before);
      return grade;
    },
  };
}
''', ret="{ state, enroll: () => false, complete: () => false, submitQuiz: () => null }"),
  sec(3, "the first lesson not in state.done, or null", r'''
// The next lesson to take.
function nextLesson(course, state) {
  const done = state.done[course.id] || [];
  return course.lessons.find((l) => !done.includes(l.id)) || null;
}
''', ret="null"),
  sec(3, "'Certificate of completion: <name> completed <title> on 10 March 2026.' with the date in en-GB long form (UTC)", r'''
// Certificate text. dateIso: "2026-03-10".
function certificate(name, course, dateIso) {
  const when = new Date(dateIso + "T00:00:00Z").toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });
  return "Certificate of completion: " + name + " completed " + course.title + " on " + when + ".";
}
''', ret='""'),
  sec(3, "'n enrolled · n completed · n min left' over the enrolled courses", r'''
// One line about all courses.
function overview(courses, state) {
  const mine = courses.filter((c) => state.enrolled.includes(c.id));
  const left = mine.reduce((s, c) => s + courseProgress(c, state).minutesLeft, 0);
  return mine.length + " enrolled · " + mine.filter((c) => isComplete(c, state)).length + " completed · " + left + " min left";
}
''', ret='""'),
 ],
 app=[
  sec(0, "", '''
const KEY = "jspa-lms";
const $ = (id) => document.querySelector("#" + id);
const bus = createBus();
let openId = null;
// Adds a notification.
function notify(text) {
  $("notices").prepend(Object.assign(document.createElement("li"), { textContent: text }));
}
'''),
  sec(1, "a card per course: title, '<done> of <total> lessons · <n> min left', a role=progressbar with aria-valuenow, and an Enroll or Open button (data-action, data-course)", '''
// Draws the course cards from the current state.
function renderCourses() {
  const state = lms.state;
  $("courses").replaceChildren(...COURSES.map((c) => {
    const p = courseProgress(c, state);
    const card = document.createElement("article");
    card.className = "card";
    card.dataset.course = c.id;
    const bar = document.createElement("div");
    bar.className = "bar";
    bar.setAttribute("role", "progressbar");
    bar.setAttribute("aria-label", c.title + " progress");
    bar.setAttribute("aria-valuemin", "0");
    bar.setAttribute("aria-valuemax", "100");
    bar.setAttribute("aria-valuenow", String(p.percent));
    bar.append(Object.assign(document.createElement("span"), { style: "width:" + p.percent + "%" }));
    const enrolled = state.enrolled.includes(c.id);
    const button = Object.assign(document.createElement("button"), { type: "button", textContent: enrolled ? "Open" : "Enroll" });
    button.dataset.action = enrolled ? "open" : "enroll";
    button.dataset.course = c.id;
    card.append(Object.assign(document.createElement("h2"), { textContent: c.title }), Object.assign(document.createElement("p"), { className: "progress-text small", textContent: p.done + " of " + p.total + " lessons · " + p.minutesLeft + " min left" }), bar, button);
    return card;
  }));
}
'''),
  sec(2, "show #detail for the course: title, next-up line, a lesson list with 'Mark complete' buttons (or '✓ Done'), and a quiz form with one fieldset of radio buttons per question", '''
// Shows one course.
function openCourse(id) {
  openId = id;
  const c = COURSES.find((x) => x.id === id);
  const state = lms.state;
  const done = state.done[id] || [];
  $("detail").hidden = false;
  $("detail-title").textContent = c.title;
  const next = nextLesson(c, state);
  $("next-up").textContent = next ? "Next up: " + next.title : done.length === c.lessons.length ? "All lessons done." : "";
  $("lessons").replaceChildren(...c.lessons.map((l) => {
    const li = document.createElement("li");
    const finished = done.includes(l.id);
    const b = Object.assign(document.createElement("button"), { type: "button", textContent: finished ? "✓ Done" : "Mark complete", disabled: finished });
    b.dataset.lesson = l.id;
    li.append(Object.assign(document.createElement("span"), { textContent: l.title + " (" + l.minutes + " min)" }), b);
    return li;
  }));
  $("quiz").replaceChildren(...c.quiz.map((q) => {
    const fs = document.createElement("fieldset");
    fs.append(Object.assign(document.createElement("legend"), { textContent: q.text }));
    q.options.forEach((o, i) => {
      const label = document.createElement("label");
      const input = Object.assign(document.createElement("input"), { type: "radio", name: q.id, value: String(i) });
      label.append(input, " " + o + " ");
      fs.append(label);
    });
    return fs;
  }), Object.assign(document.createElement("button"), { type: "submit", textContent: "Submit quiz" }));
}
'''),
  sec(2, "clicks on #courses enroll or open; clicks on #lessons complete a lesson; quiz submit collects the checked radios into { q1: 1, … } and calls lms.submitQuiz", '''
// Forwards clicks and submits to the service.
function bindEvents() {
  $("courses").addEventListener("click", (event) => {
    const b = event.target.closest("[data-action]");
    if (!b) return;
    if (b.dataset.action === "enroll") lms.enroll(b.dataset.course);
    openCourse(b.dataset.course);
  });
  $("lessons").addEventListener("click", (event) => {
    const b = event.target.closest("[data-lesson]");
    if (b) lms.complete(openId, b.dataset.lesson);
  });
  $("quiz").addEventListener("submit", (event) => {
    event.preventDefault();
    const answers = {};
    for (const input of $("quiz").querySelectorAll("input:checked")) answers[input.name] = Number(input.value);
    lms.submitQuiz(openId, answers);
  });
}
'''),
  sec(2, "bus handlers: enrolled → 'Enrolled in <title>'; lesson:completed → 'Completed <title> (<percent>%)'; quiz:graded → #quiz-result 'Quiz: c of t (p%). Passed.' or '… Not passed yet. Review q2, q3.'; every event re-renders the cards and the open course", '''
// Subscribes the page to the service's events.
function subscribe() {
  const refresh = () => {
    renderCourses();
    if (openId) openCourse(openId);
    renderOverview();
  };
  bus.on("enrolled", (e) => {
    notify("Enrolled in " + e.title);
    refresh();
  });
  bus.on("lesson:completed", (e) => {
    notify("Completed " + e.title + " (" + e.percent + "%)");
    refresh();
  });
  bus.on("quiz:graded", (g) => {
    $("quiz-result").textContent = "Quiz: " + g.correct + " of " + g.total + " (" + g.percent + "%). " + (g.passed ? "Passed." : "Not passed yet. Review " + g.wrong.join(", ") + ".");
    refresh();
  });
}
'''),
  sec(3, "#overview gets overview(COURSES, lms.state)", '''
// The summary line.
function renderOverview() {
  $("overview").textContent = overview(COURSES, lms.state);
}
'''),
  sec(3, "course:completed → notify 'Course completed: <title>', show #certificate with certificate(#learner value, course, today) and focus it; every event saves lms.state to localStorage", '''
// Certificates and saving, both driven by events.
function subscribeMore() {
  bus.on("course:completed", (e) => {
    notify("Course completed: " + e.title);
    $("certificate").hidden = false;
    $("certificate").textContent = certificate($("learner").value.trim() || "Learner", COURSES.find((c) => c.id === e.courseId), new Date().toISOString().slice(0, 10));
    $("certificate").focus();
  });
  for (const name of ["enrolled", "lesson:completed", "quiz:graded"]) bus.on(name, () => localStorage.setItem(KEY, JSON.stringify(lms.state)));
}
'''),
  sec(3, "parse KEY in try/catch; valid when enrolled is an array and done and quiz are objects; otherwise emptyState()", '''
// Loads saved progress.
function loadState() {
  try {
    const s = JSON.parse(localStorage.getItem(KEY));
    return s && Array.isArray(s.enrolled) && s.done && typeof s.done === "object" && s.quiz && typeof s.quiz === "object" ? s : emptyState();
  } catch (e) {
    return emptyState();
  }
}
''', ret="emptyState()"),
  sec(0, "", '''
const lms = createLms({ courses: COURSES, bus, state: loadState() });
subscribe();
subscribeMore();
bindEvents();
renderCourses();
renderOverview();
'''),
 ],
 tests=[
  dict(stage=1, name="The event bus", kind="value", expr="(() => { const bus = createBus(); const seen = []; const off = bus.on('x', (p) => seen.push('a' + p)); bus.on('x', (p) => seen.push('b' + p)); bus.emit('x', 1); off(); bus.emit('x', 2); bus.emit('none', 3); return seen; })()", expect=["a1", "b1", "b2"]),
  dict(stage=1, name="Completing lessons", kind="value", expr="(() => { const s = { enrolled: ['js-basics'], done: {}, quiz: {} }; const a = completeLesson(s, 'js-basics', 'vars'); let err = ''; try { completeLesson(s, 'web-a11y', 'labels'); } catch (e) { err = e.message; } return [a.done, completeLesson(a, 'js-basics', 'vars') === a, s.done, err]; })()", expect=[{"js-basics": ["vars"]}, True, {}, "Enroll in the course first."]),
  dict(stage=1, name="Progress", kind="value", expr="[courseProgress(COURSES[0], { done: { 'js-basics': ['vars'] } }), courseProgress(COURSES[1], { done: {} })]", expect=[{"done": 1, "total": 3, "percent": 33, "minutesLeft": 35}, {"done": 0, "total": 2, "percent": 0, "minutesLeft": 30}]),
  dict(stage=2, name="Grading", kind="value", expr="[gradeQuiz(COURSES[0].quiz, { q1: 1, q2: 0 }), gradeQuiz(COURSES[1].quiz, { q1: 0, q2: 1 }).passed]", expect=[{"correct": 1, "total": 3, "percent": 33, "passed": False, "wrong": ["q2", "q3"]}, True]),
  dict(stage=2, name="The service emits events, and course:completed once", kind="value", expr="(() => { const bus = createBus(); const events = []; for (const n of ['enrolled', 'lesson:completed', 'quiz:graded', 'course:completed']) bus.on(n, (e) => events.push(n + ':' + (e.percent ?? e.title))); const lms = createLms({ courses: COURSES, bus }); lms.enroll('web-a11y'); lms.complete('web-a11y', 'labels'); lms.submitQuiz('web-a11y', { q1: 0, q2: 1 }); lms.complete('web-a11y', 'focus'); lms.complete('web-a11y', 'focus'); lms.submitQuiz('web-a11y', { q1: 0, q2: 1 }); return [events, lms.enroll('web-a11y'), lms.state.quiz]; })()", expect=[["enrolled:Accessible Interfaces", "lesson:completed:50", "quiz:graded:100", "lesson:completed:100", "course:completed:Accessible Interfaces", "quiz:graded:100"], False, {"web-a11y": 100}]),
  dict(stage=3, name="Next lesson and certificate", kind="value", expr="[nextLesson(COURSES[0], { done: { 'js-basics': ['vars'] } }).title, nextLesson(COURSES[1], { done: { 'web-a11y': ['labels', 'focus'] } }), certificate('Dana Lee', COURSES[0], '2026-03-10')]", expect=["Functions", None, "Certificate of completion: Dana Lee completed JavaScript Basics on 10 March 2026."]),
  dict(stage=3, name="Overview", kind="value", expr="[overview(COURSES, { enrolled: ['js-basics', 'web-a11y'], done: { 'web-a11y': ['labels', 'focus'] }, quiz: { 'web-a11y': 100 } }), overview(COURSES, emptyState())]", expect=["2 enrolled · 1 completed · 45 min left", "0 enrolled · 0 completed · 0 min left"]),
 ],
 ui=[
  dict(stage=1, name="Course cards with progress bars", kind="check", code="const cards = document.querySelectorAll('#courses .card'); const bar = cards[0].querySelector('[role=progressbar]'); return cards.length === 2 && cards[0].querySelector('.progress-text').textContent === '0 of 3 lessons · 45 min left' && bar.getAttribute('aria-valuenow') === '0' && cards[0].querySelector('button').textContent === 'Enroll'", expectText="2 cards; '0 of 3 lessons · 45 min left'"),
  dict(stage=2, name="Enrol and complete a lesson", kind="check", code="document.querySelector('[data-action=enroll][data-course=\"js-basics\"]').click(); document.querySelector('[data-lesson=vars]').click(); const notes = [...document.querySelectorAll('#notices li')].map((li) => li.textContent); return notes.join('|') === 'Completed Variables (33%)|Enrolled in JavaScript Basics' && document.querySelector('[data-course=\"js-basics\"] .progress-text').textContent === '1 of 3 lessons · 35 min left' && document.querySelector('[data-lesson=vars]').disabled", expectText="two notices; '1 of 3 lessons · 35 min left'"),
  dict(stage=2, name="A failed quiz lists what to review", kind="check", code="document.querySelector('#quiz input[name=q1][value=\"1\"]').checked = true; document.querySelector('#quiz').requestSubmit(); return document.querySelector('#quiz-result').textContent === 'Quiz: 1 of 3 (33%). Not passed yet. Review q2, q3.'", expectText="'Quiz: 1 of 3 (33%). Not passed yet. Review q2, q3.'"),
  dict(stage=3, name="Finishing the course earns a certificate", kind="check", code="const overviewBefore = document.querySelector('#overview').textContent; document.querySelector('[data-lesson=funcs]').click(); document.querySelector('[data-lesson=arrays]').click(); for (const [q, v] of [['q1', '1'], ['q2', '1'], ['q3', '0']]) document.querySelector('#quiz input[name=' + q + '][value=\"' + v + '\"]').checked = true; document.querySelector('#quiz').requestSubmit(); const cert = document.querySelector('#certificate'); return overviewBefore === '1 enrolled · 0 completed · 35 min left' && !cert.hidden && cert.textContent.startsWith('Certificate of completion: Dana Lee completed JavaScript Basics on ') && document.activeElement === cert && document.querySelector('#overview').textContent === '1 enrolled · 1 completed · 0 min left' && document.querySelector('#next-up').textContent === 'All lessons done.'", expectText="certificate shown and focused"),
  dict(stage=3, name="Progress is saved", kind="check", code="const s = JSON.parse(localStorage.getItem('jspa-lms')); return s.enrolled.join() === 'js-basics' && s.done['js-basics'].length === 3 && s.quiz['js-basics'] === 100", expectText="saved: 3 lessons, quiz 100"),
 ],
 stages=[
  dict(n=1, slug="bus-and-progress", title="Event bus and progress", lessons=["lesson-131", "lesson-129"], goal="Model progress and build the event bus the rest of the app will use.", concepts=["publish/subscribe", "pure state updates", "derived data"],
       steps=["Read COURSES and emptyState.", "Implement createBus, completeLesson and courseProgress.", "Implement renderCourses.", "Run the tests."]),
  dict(n=2, slug="lms-service", title="The LMS service", lessons=["lesson-133", "lesson-131", "lesson-127"], goal="Put the rules in a service that announces every change.", concepts=["services own state", "events as the contract between layers", "emit exactly once"],
       steps=["Implement gradeQuiz, isComplete and createLms.", "Implement openCourse, bindEvents and subscribe.", "Enrol, complete a lesson and take the quiz.", "Run the tests."]),
  dict(n=3, slug="certificates-and-storage", title="Certificates and storage", lessons=["lesson-135", "lesson-141"], goal="React to course completion and keep progress between visits.", concepts=["new features as new subscribers", "focus management", "validating saved data"],
       steps=["Implement nextLesson, certificate and overview.", "Implement renderOverview, subscribeMore and loadState.", "Finish a course.", "Run all the tests."]),
 ],
 troubleshooting=[("The certificate appears twice.", "Emit course:completed only when the course was not complete before the action."), ("Cards do not update after a click.", "Re-render in the bus handlers; the click handler only calls the service."), ("Progress is lost after a reload.", "Save lms.state in a handler for every event.")],
 extensions=["Add a third course loaded from JSON.", "Track time spent per lesson.", "Send a reminder notice when a course has not been opened for 7 days (inject the date)."],
 prompts=prompts("Personal Learning Management System", "explain how the event bus keeps my LMS service independent of the page.", "check that course:completed can never be emitted twice.", "add a streak counter as a new subscriber."),
 sampleData={"courses.json": COURSES},
 demo="document.querySelector('[data-action=enroll]').click();",
)

# ---------------------------------------------------------------- Project 52
TICKETS = [
  {"id": "T-101", "subject": "Refund request for order 88", "priority": "high", "channel": "email", "amount": 120, "assignee": "", "tags": []},
  {"id": "T-102", "subject": "Password reset not arriving", "priority": "normal", "channel": "chat", "amount": 0, "assignee": "", "tags": []},
  {"id": "T-103", "subject": "Invoice shows wrong amount", "priority": "normal", "channel": "email", "amount": 340, "assignee": "", "tags": []},
  {"id": "T-104", "subject": "Website down for our team", "priority": "urgent", "channel": "phone", "amount": 0, "assignee": "", "tags": []},
  {"id": "T-105", "subject": "Question about refund timing", "priority": "low", "channel": "chat", "amount": 45, "assignee": "", "tags": []},
]
RULES = [
  {"id": "r1", "name": "Money questions to Billing", "match": "any", "conditions": [{"field": "subject", "op": "contains", "value": "refund"}, {"field": "subject", "op": "contains", "value": "invoice"}], "actions": [{"type": "assign", "value": "Billing"}, {"type": "tag", "value": "money"}]},
  {"id": "r2", "name": "Large amounts need review", "match": "all", "conditions": [{"field": "amount", "op": "gt", "value": "100"}], "actions": [{"type": "tag", "value": "review"}]},
  {"id": "r3", "name": "Outages go on-call", "match": "all", "conditions": [{"field": "subject", "op": "contains", "value": "down"}], "actions": [{"type": "priority", "value": "urgent"}, {"type": "assign", "value": "On-call"}], "stop": True},
  {"id": "r4", "name": "Everything else to Support", "match": "all", "conditions": [{"field": "assignee", "op": "equals", "value": ""}], "actions": [{"type": "assign", "value": "Support"}]},
]

P52 = dict(
 number=52, level=6, appTitle="Workflow Automation Designer", logicFile="workflow.js",
 logicIntro="a rule engine: operator and action strategies made by factories, rule matching, validation, a workflow runner and import/export.",
 appIntro="draws the rule list, the rule builder form, the ticket table and the run log, and handles import and export. You write this file.",
 summary="A no-code automation designer for a fictional help desk: build 'when … then …' rules, run them over five tickets and see who each ticket is assigned to, which tags it got and which rules fired. Rules can be reordered, deleted, exported as JSON and imported again.",
 problem="Automation tools look simple (when this, do that), but they need a careful engine: every operator and action must behave the same way wherever it is used, rules run in order and see each other's changes, a rule can stop the rest, and a rule file from somewhere else must be validated before it is trusted. The strategy pattern keeps each operator and action in one small function, and adding a new one does not touch the runner.",
 scope=SCOPE6,
 requirements=["Operators equals, notEquals, contains, gt and lt, made by a factory; text comparisons ignore case.", "Actions tag, assign and priority, made by a factory; actions never change the original ticket.", "A rule matches when all (or any) of its conditions match.", "Rules run in order, each one sees earlier changes, and a rule with stop ends the run for that ticket.", "Rules are validated with readable messages before they are added or imported.", "Rules can be moved up, deleted, exported as JSON and imported; the rule list is saved."],
 userStories=["As a help-desk lead, I want routine tickets routed without writing code.", "As a lead, I want to see which rules fired on each ticket.", "As a developer, I want to add an operator without changing the runner."],
 acceptance=["Running the four starting rules shows '5 tickets · 7 rule matches · 1 stopped early'.", "T-104 is assigned to On-call and T-102 to Support.", "A rule with no name shows 'Give the rule a name.'", "Importing 'hello' shows 'The file is not valid JSON.'"],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Rule list, builder form, ticket table, log, import/export box."}, {"name": "Engine", "file": "workflow.js", "role": "Strategies, matching, validation, the runner, import/export. Your work."}, {"name": "View", "file": "app.js", "role": "Renders rules and results and forwards events. Your work."}],
 flow="Run → runWorkflow(rules, TICKETS) → for each ticket, for each rule: matches? → applyActions → log · stop? → next ticket → renderTable + summary + log",
 html='''
<main class="app wide">
  <h1>Workflow Designer</h1>
  <h2>Rules (run top to bottom)</h2>
  <ol id="rules" class="list"></ol>
  <form id="rule-form" novalidate aria-describedby="rule-errors">
    <fieldset>
      <legend>New rule</legend>
      <div class="field"><label for="rule-name">Name</label><input id="rule-name" autocomplete="off"></div>
      <div class="row">
        <div class="field"><label for="cond-field">When</label><select id="cond-field"><option>subject</option><option>priority</option><option>channel</option><option>amount</option><option>assignee</option></select></div>
        <div class="field"><label for="cond-op">Operator</label><select id="cond-op"><option value="contains">contains</option><option value="equals">is</option><option value="notEquals">is not</option><option value="gt">is more than</option><option value="lt">is less than</option></select></div>
        <div class="field"><label for="cond-value">Value</label><input id="cond-value" autocomplete="off"></div>
      </div>
      <div class="row">
        <div class="field"><label for="act-type">Then</label><select id="act-type"><option value="tag">tag</option><option value="assign">assign</option><option value="priority">set priority</option></select></div>
        <div class="field"><label for="act-value">Value</label><input id="act-value" autocomplete="off"></div>
        <label class="check"><input type="checkbox" id="rule-stop"> Stop after this rule</label>
      </div>
      <button type="submit">Add rule</button>
    </fieldset>
    <ul id="rule-errors" class="errors" aria-live="polite"></ul>
  </form>
  <p><button type="button" id="run">Run workflow</button></p>
  <p id="summary" role="status"></p>
  <table class="data">
    <caption>Tickets</caption>
    <thead><tr><th scope="col">Ticket</th><th scope="col">Subject</th><th scope="col">Priority</th><th scope="col">Assignee</th><th scope="col">Tags</th></tr></thead>
    <tbody id="tickets"></tbody>
  </table>
  <h2>Run log</h2>
  <ol id="log" class="list small"></ol>
  <h2>Import and export</h2>
  <label for="io">Rules as JSON</label>
  <textarea id="io" rows="6"></textarea>
  <p class="row"><button type="button" id="export">Export</button><button type="button" id="import">Import</button></p>
  <p id="io-status" role="status"></p>
</main>
''',
 css=".app.wide { max-width: 900px; }\n.errors { color: #b00020; }\n.check { display: flex; gap: 6px; align-items: center; }\ntable.data { border-collapse: collapse; width: 100%; }\ntable.data th, table.data td { border-bottom: 1px solid #dde2ea; padding: 6px; text-align: left; }\n#rules li { display: flex; gap: 8px; align-items: center; justify-content: space-between; }\ntextarea { width: 100%; font-family: ui-monospace, monospace; }",
 logic=[
  sec(0, "", '''
// Fictional help-desk tickets and the starting rules.
const TICKETS = %s;
const DEFAULT_RULES = %s;
const FIELDS = ["subject", "priority", "channel", "amount", "assignee"];
''' % (_json.dumps(TICKETS, indent=2), _json.dumps(RULES, indent=2))),
  sec(1, "return an object of strategies (actual, expected) → boolean: equals and notEquals compare lower-case text, contains uses includes on lower-case text, gt and lt compare Number(actual) with Number(expected)", r'''
// Factory for the operator strategies. Each one: (actual, expected) => boolean.
function makeOperators() {
  const text = (v) => String(v ?? "").toLowerCase();
  return {
    equals: (a, b) => text(a) === text(b),
    notEquals: (a, b) => text(a) !== text(b),
    contains: (a, b) => text(a).includes(text(b)),
    gt: (a, b) => Number(a) > Number(b),
    lt: (a, b) => Number(a) < Number(b),
  };
}
''', ret="{}"),
  sec(1, "return an object of strategies (record, value) → new record: tag adds value to tags once, assign sets assignee, priority sets priority", r'''
// Factory for the action strategies. Each one returns a new record.
function makeActions() {
  return {
    tag: (r, v) => (r.tags.includes(v) ? r : { ...r, tags: [...r.tags, v] }),
    assign: (r, v) => ({ ...r, assignee: v }),
    priority: (r, v) => ({ ...r, priority: v }),
  };
}
''', ret="{}"),
  sec(0, "", '''
const OPERATORS = makeOperators();
const ACTIONS = makeActions();
const OP_WORDS = { equals: "is", notEquals: "is not", contains: "contains", gt: "is more than", lt: "is less than" };
const ACTION_WORDS = { tag: "tag", assign: "assign", priority: "set priority" };
'''),
  sec(1, "test each condition with OPERATORS[op](record[field], value); rule.match 'any' needs one, otherwise all", r'''
// Does the rule match the record?
function matches(rule, record) {
  const test = (c) => OPERATORS[c.op](record[c.field], c.value);
  return rule.match === "any" ? rule.conditions.some(test) : rule.conditions.every(test);
}
''', ret="false"),
  sec(1, "reduce over the actions, each ACTIONS[type](record, value) returning a new record", r'''
// Applies actions in order and returns the new record.
function applyActions(record, actions) {
  return actions.reduce((r, a) => ACTIONS[a.type](r, a.value), record);
}
''', ret="record"),
  sec(1, "'When subject contains \"refund\" or subject contains \"invoice\" → assign Billing, tag money' (and/or from match; ' (then stop)' when stop)", r'''
// The rule in plain words.
function describeRule(rule) {
  const when = rule.conditions.map((c) => c.field + " " + OP_WORDS[c.op] + ' "' + c.value + '"').join(rule.match === "any" ? " or " : " and ");
  const then = rule.actions.map((a) => ACTION_WORDS[a.type] + " " + a.value).join(", ");
  return "When " + when + " → " + then + (rule.stop ? " (then stop)" : "");
}
''', ret='""'),
  sec(2, "messages: 'Give the rule a name.', 'Add at least one condition.', 'Add at least one action.', 'Condition n: unknown field \"x\".', 'Condition n: unknown operator \"x\".', 'Condition n: gt needs a number.', 'Action n: unknown action \"x\".', 'Action n: needs a value.'", r'''
// Checks a rule. Returns a list of messages (empty when valid).
function validateRule(rule) {
  const errors = [];
  if (!rule || typeof rule !== "object") return ["A rule must be an object."];
  if (!String(rule.name || "").trim()) errors.push("Give the rule a name.");
  const conditions = Array.isArray(rule.conditions) ? rule.conditions : [];
  const actions = Array.isArray(rule.actions) ? rule.actions : [];
  if (!conditions.length) errors.push("Add at least one condition.");
  if (!actions.length) errors.push("Add at least one action.");
  conditions.forEach((c, i) => {
    const n = "Condition " + (i + 1) + ": ";
    if (!FIELDS.includes(c.field)) errors.push(n + 'unknown field "' + c.field + '".');
    if (!Object.hasOwn(OPERATORS, c.op)) errors.push(n + 'unknown operator "' + c.op + '".');
    else if ((c.op === "gt" || c.op === "lt") && (String(c.value).trim() === "" || Number.isNaN(Number(c.value)))) errors.push(n + c.op + " needs a number.");
  });
  actions.forEach((a, i) => {
    const n = "Action " + (i + 1) + ": ";
    if (!Object.hasOwn(ACTIONS, a.type)) errors.push(n + 'unknown action "' + a.type + '".');
    else if (!String(a.value ?? "").trim()) errors.push(n + "needs a value.");
  });
  return errors;
}
''', ret="[]"),
  sec(2, "for each record, run the rules in order on the updated record; log { record, rule } for each match; a matching rule with stop ends that record (count it in stopped); counts[rule.id] = matches", r'''
// Runs every rule over every record. Returns { records, log, counts, stopped }.
function runWorkflow(rules, records) {
  const log = [];
  const counts = Object.fromEntries(rules.map((r) => [r.id, 0]));
  let stopped = 0;
  const out = records.map((original) => {
    let record = original;
    for (const rule of rules) {
      if (!matches(rule, record)) continue;
      record = applyActions(record, rule.actions);
      counts[rule.id] += 1;
      log.push({ record: record.id, rule: rule.name });
      if (rule.stop) {
        stopped += 1;
        break;
      }
    }
    return record;
  });
  return { records: out, log, counts, stopped };
}
''', ret="{ records, log: [], counts: {}, stopped: 0 }"),
  sec(2, "'5 tickets · 7 rule matches · 1 stopped early' (use 'match' and 'ticket' for 1)", r'''
// One line about a run.
function summarize(result) {
  const n = result.records.length, m = result.log.length;
  return n + (n === 1 ? " ticket" : " tickets") + " · " + m + (m === 1 ? " rule match" : " rule matches") + " · " + result.stopped + " stopped early";
}
''', ret='""'),
  sec(3, "return a new array with the rule moved by delta (-1 up, 1 down); unchanged copy at the ends or for an unknown id", r'''
// Moves a rule up or down (pure).
function moveRule(rules, id, delta) {
  const i = rules.findIndex((r) => r.id === id);
  const j = i + delta;
  const copy = [...rules];
  if (i < 0 || j < 0 || j >= rules.length) return copy;
  [copy[i], copy[j]] = [copy[j], copy[i]];
  return copy;
}
''', ret="rules"),
  sec(3, "JSON.stringify({ version: 1, rules }, null, 2)", r'''
// Rules as a JSON file.
function exportRules(rules) {
  return JSON.stringify({ version: 1, rules }, null, 2);
}
''', ret='""'),
  sec(3, "parse in try/catch ('The file is not valid JSON.'); need version 1 and a rules array ('Not a workflow file.'); keep the valid rules and report 'Rule n (name): message' for the others", r'''
// Reads a workflow file. Returns { rules, errors }; invalid rules are left out.
function importRules(text) {
  let data;
  try {
    data = JSON.parse(text);
  } catch (e) {
    return { rules: [], errors: ["The file is not valid JSON."] };
  }
  if (!data || data.version !== 1 || !Array.isArray(data.rules)) return { rules: [], errors: ["Not a workflow file."] };
  const rules = [], errors = [];
  data.rules.forEach((rule, i) => {
    const problems = validateRule(rule);
    if (problems.length) errors.push(...problems.map((p) => "Rule " + (i + 1) + " (" + (rule && rule.name ? rule.name : "no name") + "): " + p));
    else rules.push({ ...rule, id: String(rule.id || "r" + (i + 1)) });
  });
  return { rules, errors };
}
''', ret="{ rules: [], errors: [] }"),
 ],
 app=[
  sec(0, "", '''
const KEY = "jspa-workflow";
const $ = (id) => document.querySelector("#" + id);
let rules = loadRules();
let lastRun = null;
let nextId = 100;
'''),
  sec(1, "one li per rule: describeRule text plus Up and Delete buttons (data-move, data-delete with the rule id; aria-label naming the rule)", '''
// Draws the rule list.
function renderRules() {
  $("rules").replaceChildren(...rules.map((rule) => {
    const li = document.createElement("li");
    li.dataset.id = rule.id;
    const text = Object.assign(document.createElement("span"), { className: "rule-text", textContent: rule.name + ": " + describeRule(rule) });
    const up = Object.assign(document.createElement("button"), { type: "button", textContent: "Up" });
    up.dataset.move = rule.id;
    up.setAttribute("aria-label", "Move " + rule.name + " up");
    const del = Object.assign(document.createElement("button"), { type: "button", textContent: "Delete" });
    del.dataset.delete = rule.id;
    del.setAttribute("aria-label", "Delete " + rule.name);
    li.append(text, up, del);
    return li;
  }));
}
'''),
  sec(1, "a row per record: id, subject, priority, assignee (or '—'), tags joined with ', ' (or '—')", '''
// Draws the ticket table.
function renderTable(records) {
  $("tickets").replaceChildren(...records.map((r) => {
    const tr = document.createElement("tr");
    tr.dataset.id = r.id;
    for (const v of [r.id, r.subject, r.priority, r.assignee || "—", r.tags.join(", ") || "—"]) tr.append(Object.assign(document.createElement("td"), { textContent: v }));
    return tr;
  }));
}
'''),
  sec(2, "run: lastRun = runWorkflow(rules, TICKETS); table, summary and a log line 'T-101: Money questions to Billing' per match", '''
// Runs the workflow and shows the result.
function run() {
  lastRun = runWorkflow(rules, TICKETS);
  renderTable(lastRun.records);
  $("summary").textContent = summarize(lastRun);
  $("log").replaceChildren(...lastRun.log.map((e) => Object.assign(document.createElement("li"), { textContent: e.record + ": " + e.rule })));
}
'''),
  sec(2, "build a rule from the form (one condition, one action); show validateRule messages in #rule-errors or add it, save, reset and re-render", '''
// The builder form.
function bindForm() {
  $("rule-form").addEventListener("submit", (event) => {
    event.preventDefault();
    const rule = {
      id: "r" + nextId,
      name: $("rule-name").value.trim(),
      match: "all",
      conditions: [{ field: $("cond-field").value, op: $("cond-op").value, value: $("cond-value").value.trim() }],
      actions: [{ type: $("act-type").value, value: $("act-value").value.trim() }],
    };
    if ($("rule-stop").checked) rule.stop = true;
    const errors = validateRule(rule);
    $("rule-errors").replaceChildren(...errors.map((e) => Object.assign(document.createElement("li"), { textContent: e })));
    if (errors.length) return;
    nextId += 1;
    rules = [...rules, rule];
    save();
    $("rule-form").reset();
    renderRules();
  });
  $("run").addEventListener("click", run);
}
'''),
  sec(3, "clicks on #rules: data-move → moveRule(rules, id, -1); data-delete → remove; then save and renderRules", '''
// Reorders and deletes rules.
function bindRuleList() {
  $("rules").addEventListener("click", (event) => {
    const move = event.target.closest("[data-move]");
    const del = event.target.closest("[data-delete]");
    if (move) rules = moveRule(rules, move.dataset.move, -1);
    else if (del) rules = rules.filter((r) => r.id !== del.dataset.delete);
    else return;
    save();
    renderRules();
  });
}
'''),
  sec(3, "Export puts exportRules(rules) in #io; Import runs importRules(#io), reports 'Imported n rules.' plus the errors, and replaces the rules only when at least one is valid", '''
// Import and export.
function bindImportExport() {
  $("export").addEventListener("click", () => {
    $("io").value = exportRules(rules);
    $("io-status").textContent = "Exported " + rules.length + " rules.";
  });
  $("import").addEventListener("click", () => {
    const result = importRules($("io").value);
    if (result.rules.length) {
      rules = result.rules;
      save();
      renderRules();
    }
    $("io-status").textContent = [result.rules.length ? "Imported " + result.rules.length + " rules." : "Nothing imported.", ...result.errors].join(" ");
  });
}
'''),
  sec(3, "write exportRules(rules) to KEY", '''
// Saves the rule list.
function save() {
  localStorage.setItem(KEY, exportRules(rules));
}
'''),
  sec(3, "read KEY with importRules and fall back to a copy of DEFAULT_RULES", '''
// Loads the rule list.
function loadRules() {
  const saved = localStorage.getItem(KEY);
  const result = saved ? importRules(saved) : { rules: [] };
  return result.rules.length ? result.rules : structuredClone(DEFAULT_RULES);
}
''', ret="structuredClone(DEFAULT_RULES)"),
  sec(0, "", '''
bindForm();
bindRuleList();
bindImportExport();
renderRules();
renderTable(TICKETS);
'''),
 ],
 tests=[
  dict(stage=1, name="Operator strategies", kind="value", expr="(() => { const o = makeOperators(); return [o.equals('High', 'high'), o.notEquals('a', 'A'), o.contains('Refund request', 'REFUND'), o.gt(120, '100'), o.lt('45', '10'), o.equals('', '')]; })()", expect=[True, False, True, True, False, True]),
  dict(stage=1, name="Action strategies never change the original", kind="value", expr="(() => { const a = makeActions(); const t = TICKETS[0]; const r = a.tag(a.tag(a.assign(t, 'Billing'), 'money'), 'money'); return [r.assignee, r.tags, t.tags, t.assignee, a.priority(t, 'low').priority]; })()", expect=["Billing", ["money"], [], "", "low"]),
  dict(stage=1, name="Matching all and any", kind="value", expr="[TICKETS.filter((t) => matches(DEFAULT_RULES[0], t)).map((t) => t.id), TICKETS.filter((t) => matches(DEFAULT_RULES[1], t)).map((t) => t.id), matches({ match: 'all', conditions: [{ field: 'channel', op: 'equals', value: 'chat' }, { field: 'amount', op: 'gt', value: '10' }] }, TICKETS[4])]", expect=[["T-101", "T-103", "T-105"], ["T-101", "T-103"], True]),
  dict(stage=1, name="Applying and describing", kind="value", expr="[applyActions(TICKETS[3], DEFAULT_RULES[2].actions).assignee, describeRule(DEFAULT_RULES[0]), describeRule(DEFAULT_RULES[2])]", expect=["On-call", "When subject contains \"refund\" or subject contains \"invoice\" → assign Billing, tag money", "When subject contains \"down\" → set priority urgent, assign On-call (then stop)"]),
  dict(stage=2, name="Validation messages", kind="value", expr="[validateRule({ name: ' ', conditions: [], actions: [] }), validateRule({ name: 'x', conditions: [{ field: 'colour', op: 'like', value: 'a' }, { field: 'amount', op: 'gt', value: 'lots' }], actions: [{ type: 'email', value: 'a' }, { type: 'tag', value: '' }] }), validateRule(DEFAULT_RULES[3])]", expect=[["Give the rule a name.", "Add at least one condition.", "Add at least one action."], ["Condition 1: unknown field \"colour\".", "Condition 1: unknown operator \"like\".", "Condition 2: gt needs a number.", "Action 1: unknown action \"email\".", "Action 2: needs a value."], []]),
  dict(stage=2, name="Running the workflow", kind="value", expr="(() => { const r = runWorkflow(DEFAULT_RULES, TICKETS); return [r.records.map((t) => t.assignee + '/' + t.tags.join('+')), r.counts, r.stopped, r.log.length, summarize(r), TICKETS[0].assignee]; })()", expect=[["Billing/money+review", "Support/", "Billing/money+review", "On-call/", "Billing/money"], {"r1": 3, "r2": 2, "r3": 1, "r4": 1}, 1, 7, "5 tickets · 7 rule matches · 1 stopped early", ""]),
  dict(stage=2, name="Rule order matters", kind="value", expr="runWorkflow([DEFAULT_RULES[3], DEFAULT_RULES[0]], [TICKETS[0]]).records[0].assignee", expect="Billing"),
  dict(stage=3, name="Moving rules", kind="value", expr="[moveRule(DEFAULT_RULES, 'r2', -1).map((r) => r.id), moveRule(DEFAULT_RULES, 'r1', -1).map((r) => r.id), moveRule(DEFAULT_RULES, 'r4', 1).map((r) => r.id), DEFAULT_RULES[0].id]", expect=[["r2", "r1", "r3", "r4"], ["r1", "r2", "r3", "r4"], ["r1", "r2", "r3", "r4"], "r1"]),
  dict(stage=3, name="Import and export", kind="value", expr="(() => { const back = importRules(exportRules(DEFAULT_RULES)); const mixed = importRules(JSON.stringify({ version: 1, rules: [DEFAULT_RULES[1], { name: 'Bad', conditions: [], actions: [{ type: 'tag', value: 'x' }] }] })); return [back.rules.length, back.errors, importRules('hello').errors, importRules('{\"rules\": []}').errors, mixed.rules.map((r) => r.id), mixed.errors]; })()", expect=[4, [], ["The file is not valid JSON."], ["Not a workflow file."], ["r2"], ["Rule 2 (Bad): Add at least one condition."]]),
 ],
 ui=[
  dict(stage=1, name="Rules and tickets are listed", kind="check", code="const items = [...document.querySelectorAll('#rules li')]; const row = document.querySelector('#tickets tr[data-id=\"T-104\"]'); return items.length === 4 && items[2].querySelector('.rule-text').textContent === 'Outages go on-call: When subject contains \"down\" → set priority urgent, assign On-call (then stop)' && document.querySelectorAll('#tickets tr').length === 5 && row.cells[3].textContent === '—'", expectText="4 rules, 5 tickets"),
  dict(stage=2, name="Running assigns every ticket", kind="check", code="document.querySelector('#run').click(); const cell = (id, i) => document.querySelector('#tickets tr[data-id=\"' + id + '\"]').cells[i].textContent; return document.querySelector('#summary').textContent === '5 tickets · 7 rule matches · 1 stopped early' && cell('T-104', 3) === 'On-call' && cell('T-102', 3) === 'Support' && cell('T-101', 4) === 'money, review' && document.querySelectorAll('#log li').length === 7 && document.querySelector('#log li').textContent === 'T-101: Money questions to Billing'", expectText="'5 tickets · 7 rule matches · 1 stopped early'"),
  dict(stage=2, name="The builder validates and adds rules", kind="check", code="const form = document.querySelector('#rule-form'); document.querySelector('#cond-op').value = 'gt'; document.querySelector('#cond-value').value = 'many'; form.requestSubmit(); const errors = [...document.querySelectorAll('#rule-errors li')].map((li) => li.textContent).join('|'); document.querySelector('#rule-name').value = 'Chats are quick'; document.querySelector('#cond-field').value = 'channel'; document.querySelector('#cond-op').value = 'equals'; document.querySelector('#cond-value').value = 'chat'; document.querySelector('#act-value').value = 'quick'; form.requestSubmit(); document.querySelector('#run').click(); return errors === 'Give the rule a name.|Condition 1: gt needs a number.|Action 1: needs a value.' && document.querySelectorAll('#rules li').length === 5 && document.querySelector('#tickets tr[data-id=\"T-105\"]').cells[4].textContent === 'money, quick'", expectText="three messages, then a fifth rule"),
  dict(stage=3, name="Reorder and delete", kind="check", code="document.querySelector('[data-move=\"r4\"]').click(); const order = [...document.querySelectorAll('#rules li')].map((li) => li.dataset.id).join(); document.querySelector('[data-delete=\"r3\"]').click(); document.querySelector('#run').click(); return order === 'r1,r2,r4,r3,r100' && ![...document.querySelectorAll('#rules li')].some((li) => li.dataset.id === 'r3') && document.querySelector('#tickets tr[data-id=\"T-104\"]').cells[3].textContent === 'Support' && JSON.parse(localStorage.getItem('jspa-workflow')).rules.every((r) => r.id !== 'r3')", expectText="r4 moved up, r3 deleted and saved"),
  dict(stage=3, name="Export and import", kind="check", code="document.querySelector('#export').click(); const exported = JSON.parse(document.querySelector('#io').value); document.querySelector('#io').value = 'hello'; document.querySelector('#import').click(); const bad = document.querySelector('#io-status').textContent; document.querySelector('#io').value = JSON.stringify({ version: 1, rules: [exported.rules[0]] }); document.querySelector('#import').click(); return exported.version === 1 && bad === 'Nothing imported. The file is not valid JSON.' && document.querySelector('#io-status').textContent === 'Imported 1 rules.' && document.querySelectorAll('#rules li').length === 1", expectText="'The file is not valid JSON.', then 1 rule imported"),
 ],
 stages=[
  dict(n=1, slug="strategies-and-matching", title="Strategies and matching", lessons=["lesson-132", "lesson-129"], goal="Build the operators and actions as strategies and match rules against tickets.", concepts=["strategy pattern", "factory functions", "pure updates"],
       steps=["Read TICKETS and DEFAULT_RULES.", "Implement makeOperators, makeActions, matches, applyActions and describeRule.", "Implement renderRules and renderTable.", "Run the tests."]),
  dict(n=2, slug="runner-and-builder", title="The runner and the builder", lessons=["lesson-127", "lesson-133"], goal="Run rules in order, stop when asked, and validate new rules.", concepts=["ordered rule evaluation", "validation messages", "run logs"],
       steps=["Implement validateRule, runWorkflow and summarize.", "Implement run and bindForm.", "Run the workflow and add a rule.", "Run the tests."]),
  dict(n=3, slug="manage-and-share", title="Manage and share rules", lessons=["lesson-135", "lesson-145"], goal="Reorder, delete, export and import rules safely.", concepts=["untrusted input", "partial imports", "persistence"],
       steps=["Implement moveRule, exportRules and importRules.", "Implement bindRuleList, bindImportExport, save and loadRules.", "Export, edit and import a file.", "Run all the tests."]),
 ],
 troubleshooting=[("A later rule does not see an earlier rule's assignee.", "Pass the updated record to the next rule, not the original."), ("'amount is more than 100' matches nothing.", "Convert both sides with Number() in gt and lt."), ("An imported file breaks the page.", "Validate every rule and keep only the valid ones.")],
 extensions=["Add a startsWith operator: only makeOperators and the select change.", "Allow several conditions and actions in the builder.", "Add a dry-run mode that lists what would change without applying it."],
 prompts=prompts("Workflow Automation Designer", "explain why makeOperators returns small functions instead of one big switch.", "check that runWorkflow never changes the TICKETS array.", "add an 'email' action that only records a message in the log."),
 sampleData={"tickets.json": TICKETS, "rules.json": {"version": 1, "rules": RULES}},
 demo="document.querySelector('#run').click();",
)

# ---------------------------------------------------------------- Project 53
DOCS = [
  {"id": "notes", "title": "Design review notes", "text": "The design review on 2026-03-12 approved the new onboarding flow. The onboarding pilot has a budget of $4,500 and ends on 2026-04-30. The pilot team will test onboarding with twelve customers. Questions about the pilot go to mira@example.com. Everyone was happy with the fast prototype."},
  {"id": "complaint", "title": "Customer complaint", "text": "My order arrived late and the desk lamp was broken. I paid $89.99 on 2026-02-02 and I would like a refund for the lamp. Please reply to ken@example.com. This is the second slow delivery this year, and the delivery tracking never updated."},
  {"id": "release", "title": "Release note", "text": "Version 3 adds offline search and faster sync. Sync is now 40% faster on large projects, and search works without a connection. The update ships on 2026-05-06 for every plan. Send feedback about search or sync to support@example.com."},
]

P53 = dict(
 number=53, level=6, appTitle="AI-Assisted Document Analysis", logicFile="analysis.js",
 logicIntro="document analysis: local statistics, keywords and entities, two interchangeable AI providers (an offline fixture and the academy's practice AI), a fallback runner and a check that the AI's summary is supported by the document.",
 appIntro="draws the document picker, the local analysis, the AI results with their checks, and the provider and outage controls. You write this file.",
 summary="Analyse fictional documents: word counts, keywords, emails, dates and amounts are computed locally; a summary and a sentiment come from an AI provider. The provider is injected (an offline fixture by default, the academy's practice AI on the website), failures fall back to the fixture, and every summary is checked against the document before it is trusted.",
 problem="Adding AI to an application raises engineering questions, not only prompt questions: the code must work without the AI, a failed or rate-limited request must not break the page, the provider must be swappable for tests, and AI output must be checked before it is shown as fact. This project answers each one with ordinary JavaScript: dependency injection, a fallback runner and a verification function.",
 scope=SCOPE6 + " The AI part uses an offline fixture provider by default. On the academy website you can switch to the practice AI (a rule-based stand-in at https://api.example.com/ai/chat with the fictional key demo-ai-key, five requests per run). Never put a real API key in browser code: a real application calls the AI from its server.",
 requirements=["Local analysis with no AI: words, sentences, reading time, average sentence length, top keywords, emails, dates and amounts.", "Providers share one interface: { name, complete(task, text) }; the fixture works offline and the practice AI uses fetch with an Authorization header.", "Prompts are built in one place and long documents are trimmed at a word boundary.", "runTask tries providers in order and records every failure.", "Summaries are verified: not empty, shorter than the document, and every number and email in them appears in the document.", "The page shows which provider answered, the verification result and any fallback, and stays usable while waiting."],
 userStories=["As a reader, I want a quick summary and the key facts of a document.", "As a user, I want the page to keep working when the AI is down.", "As an engineer, I want to test the analysis without calling an AI service."],
 acceptance=["The design notes show '45 words · 5 sentences · 1 min read · 9 words per sentence' and the keyword 'onboarding (3)'.", "The summary says 'By Offline fixture' and 'Checked: every number and email appears in the document.'", "With the outage switch on, the result says 'Used Offline fixture after: AI service unavailable (simulated).'"],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Picker, text, analysis panels, provider controls."}, {"name": "Analysis and providers", "file": "analysis.js", "role": "Local analysis, providers, prompts, fallback, verification. Your work."}, {"name": "View", "file": "app.js", "role": "Renders results, chooses providers, shows progress. Your work."}],
 flow="Pick a document → local analysis (instant) · Analyze → analyzeDocument(doc, providers) → runTask(summarize) + runTask(classify) → first provider that answers → verifySummary → render with 'By …' and the check",
 html='''
<main class="app wide">
  <h1>Document Analysis</h1>
  <div class="row">
    <div class="field"><label for="doc">Document</label><select id="doc"></select></div>
    <div class="field"><label for="provider">AI provider</label><select id="provider"><option value="fixture">Offline fixture</option><option value="practice">Practice AI (academy website only)</option></select></div>
    <label class="check"><input type="checkbox" id="outage"> Simulate an AI outage</label>
  </div>
  <label for="text">Text</label>
  <textarea id="text" rows="6"></textarea>
  <p><button type="button" id="analyze">Analyze with AI</button></p>
  <p id="status" role="status"></p>
  <section aria-labelledby="local-h"><h2 id="local-h">Local analysis</h2>
    <p id="stats"></p>
    <h3>Keywords</h3><ul id="keywords" class="chips"></ul>
    <h3>Facts found</h3><ul id="entities"></ul>
  </section>
  <section id="ai" aria-labelledby="ai-h" aria-live="polite"><h2 id="ai-h">AI results</h2>
    <p id="summary"></p>
    <p id="summary-by" class="muted small"></p>
    <p id="summary-check"></p>
    <p id="sentiment"></p>
  </section>
</main>
''',
 css=".app.wide { max-width: 860px; }\n.check { display: flex; gap: 6px; align-items: center; }\ntextarea { width: 100%; }\n.chips { display: flex; flex-wrap: wrap; gap: 6px; list-style: none; padding: 0; }\n.chips li { background: #eef2f8; border-radius: 99px; padding: 2px 10px; }\n.ok { color: #1f7a3a; }\n.warn { color: #a04500; }\n[aria-busy=true] { opacity: 0.6; }",
 logic=[
  sec(0, "", '''
// Fictional documents.
const DOCUMENTS = %s;
// The academy's practice AI (website only). demo-ai-key is a fictional practice key.
// Never put a real API key in browser code: real applications call the AI from their server.
const AI_URL = "https://api.example.com/ai/chat";
const PRACTICE_KEY = "demo-ai-key";
const STOPWORDS = new Set("the and for with this that from your have will about would every there their after without".split(" "));
const NEGATIVE = /\\b(bad|slow|broken|late|refund|terrible)\\b/i;
const POSITIVE = /\\b(good|great|happy|fast|faster|excellent|thanks)\\b/i;
''' % _json.dumps(DOCS, indent=2)),
  sec(1, "split after . ! or ? followed by whitespace; trim; drop empty pieces", r'''
// Sentences in a text.
function splitSentences(text) {
  return text.split(/(?<=[.!?])\s+/).map((s) => s.trim()).filter(Boolean);
}
''', ret="[]"),
  sec(1, "{ words, sentences, readingMinutes (ceil words/200, at least 1 when there are words), avgSentence (one decimal) }", r'''
// Counts for a text.
function wordStats(text) {
  const words = (text.match(/\S+/g) || []).length;
  const sentences = splitSentences(text).length;
  return { words, sentences, readingMinutes: words ? Math.max(1, Math.ceil(words / 200)) : 0, avgSentence: sentences ? Math.round((words / sentences) * 10) / 10 : 0 };
}
''', ret="{ words: 0, sentences: 0, readingMinutes: 0, avgSentence: 0 }"),
  sec(1, "remove emails, take lower-case words of 4+ letters not in STOPWORDS, count them, sort by count then alphabetically, keep n as { word, count }", r'''
// The most frequent meaningful words.
function keywords(text, n = 5) {
  const counts = new Map();
  for (const w of text.replace(/[\w.+-]+@[\w-]+(?:\.[\w-]+)+/g, " ").toLowerCase().match(/[a-z]{4,}/g) || []) {
    if (!STOPWORDS.has(w)) counts.set(w, (counts.get(w) || 0) + 1);
  }
  return [...counts].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0])).slice(0, n).map(([word, count]) => ({ word, count }));
}
''', ret="[]"),
  sec(1, "{ emails, dates (YYYY-MM-DD), amounts ($1,200.50 → 1200.5) }", r'''
// Facts that can be found without AI.
function extractEntities(text) {
  return {
    emails: text.match(/[\w.+-]+@[\w-]+(?:\.[\w-]+)+/g) || [],
    dates: text.match(/\b\d{4}-\d{2}-\d{2}\b/g) || [],
    amounts: (text.match(/\$\d[\d,]*(?:\.\d{2})?/g) || []).map((a) => Number(a.replace(/[$,]/g, ""))),
  };
}
''', ret="{ emails: [], dates: [], amounts: [] }"),
  sec(2, "'task: text', trimming text longer than max at the last space before max and adding ' …'", r'''
// One place that builds prompts. Long texts are trimmed at a word boundary.
function buildPrompt(task, text, max = 1200) {
  const clean = text.trim().replace(/\s+/g, " ");
  if (clean.length <= max) return task + ": " + clean;
  const cut = clean.slice(0, max);
  return task + ": " + cut.slice(0, cut.lastIndexOf(" ") > 0 ? cut.lastIndexOf(" ") : max) + " …";
}
''', ret='""'),
  sec(2, "{ name: 'Offline fixture', async complete(task, text) }: summarize → first sentence; classify → negative/positive/neutral with NEGATIVE and POSITIVE; tags → 'Tags: ' + top 3 keywords; other tasks throw", r'''
// A provider that needs no network: predictable answers for tests and offline use.
function createFixtureProvider() {
  return {
    name: "Offline fixture",
    async complete(task, text) {
      if (task === "summarize") return splitSentences(text)[0] || "";
      if (task === "classify") return NEGATIVE.test(text) ? "negative" : POSITIVE.test(text) ? "positive" : "neutral";
      if (task === "tags") return "Tags: " + keywords(text, 3).map((k) => k.word).join(", ");
      throw new Error("The fixture cannot do " + task + ".");
    },
  };
}
''', ret="{ name: 'Offline fixture', complete: async () => '' }"),
  sec(2, "{ name: 'Practice AI', async complete(task, text) }: POST AI_URL with JSON { prompt: buildPrompt(task, text) } and Authorization: Bearer <key>; non-OK → Error('AI request failed (status): message'); return data.reply", r'''
// The academy's practice AI. fetchFn is injected so tests never call the network.
function createPracticeAiProvider({ fetchFn, url = AI_URL, key = PRACTICE_KEY }) {
  return {
    name: "Practice AI",
    async complete(task, text) {
      const response = await fetchFn(url, {
        method: "POST",
        headers: { "Content-Type": "application/json", Authorization: "Bearer " + key },
        body: JSON.stringify({ prompt: buildPrompt(task, text) }),
      });
      const data = await response.json().catch(() => ({}));
      if (!response.ok) throw new Error("AI request failed (" + response.status + "): " + (data.error || "no details"));
      return String(data.reply ?? "");
    },
  };
}
''', ret="{ name: 'Practice AI', complete: async () => '' }"),
  sec(2, "try each provider in order; return { text, by: provider.name, failures: ['Name: message', …] }; if all fail throw Error('No provider could answer: …')", r'''
// Runs one task with fallback.
async function runTask(providers, task, text) {
  const failures = [];
  for (const p of providers) {
    try {
      return { text: await p.complete(task, text), by: p.name, failures };
    } catch (error) {
      failures.push(p.name + ": " + error.message);
    }
  }
  throw new Error("No provider could answer: " + failures.join("; "));
}
''', ret="{ text: '', by: '', failures: [] }"),
  sec(2, "await summarize and classify with runTask; return { stats, keywords, entities, summary: { …, check: verifySummary(text, doc) }, sentiment }", r'''
// The whole analysis: local facts plus AI results, each AI result labelled with its provider.
async function analyzeDocument(text, providers) {
  const summary = await runTask(providers, "summarize", text);
  const sentiment = await runTask(providers, "classify", text);
  return { stats: wordStats(text), keywords: keywords(text), entities: extractEntities(text), summary: { ...summary, check: verifySummary(summary.text, text) }, sentiment };
}
''', ret="{ stats: wordStats(text), keywords: [], entities: extractEntities(text), summary: { text: '', by: '', failures: [], check: { ok: true, problems: [] } }, sentiment: { text: '', by: '', failures: [] } }"),
  sec(3, "problems: 'Summary is empty.', 'Summary is longer than the document.', 'Number n is not in the document.' (numbers without commas), 'Email x is not in the document.'; ok when none", r'''
// Checks an AI summary against its source before it is trusted.
function verifySummary(summary, source) {
  const problems = [];
  const s = String(summary || "").trim();
  if (!s) problems.push("Summary is empty.");
  if (s.length > source.trim().length) problems.push("Summary is longer than the document.");
  const numbers = (t) => (t.replace(/[\w.+-]+@[\w-]+(?:\.[\w-]+)+/g, " ").match(/\d[\d,]*(?:\.\d+)?/g) || []).map((n) => Number(n.replace(/,/g, "")));
  const known = new Set(numbers(source));
  for (const n of new Set(numbers(s))) if (!known.has(n)) problems.push("Number " + n + " is not in the document.");
  for (const e of extractEntities(s).emails) if (!source.includes(e)) problems.push("Email " + e + " is not in the document.");
  return { ok: problems.length === 0, problems };
}
''', ret="{ ok: true, problems: [] }"),
 ],
 app=[
  sec(0, "", '''
const $ = (id) => document.querySelector("#" + id);
const fixture = createFixtureProvider();
const practice = createPracticeAiProvider({ fetchFn: (...args) => fetch(...args) });
// The practice AI answers only on the academy website, where the sandbox provides it.
const practiceAvailable = typeof academy === "object";
let ready = Promise.resolve();
'''),
  sec(1, "fill #doc with the DOCUMENTS (value = id), put the first text in #text; changing #doc replaces the text; both re-render the local analysis", '''
// The document picker.
function bindDocuments() {
  $("doc").replaceChildren(...DOCUMENTS.map((d) => Object.assign(document.createElement("option"), { value: d.id, textContent: d.title })));
  $("text").value = DOCUMENTS[0].text;
  $("doc").addEventListener("change", () => {
    $("text").value = DOCUMENTS.find((d) => d.id === $("doc").value).text;
    renderLocal();
  });
  $("text").addEventListener("input", renderLocal);
}
'''),
  sec(1, "#stats '45 words · 5 sentences · 1 min read · 9 words per sentence'; keyword chips 'onboarding (3)'; entities 'Email: …', 'Date: …', 'Amount: $4,500.00' (or 'No emails, dates or amounts found.')", '''
// Local analysis: instant and works offline.
function renderLocal() {
  const text = $("text").value;
  const s = wordStats(text);
  $("stats").textContent = s.words + " words · " + s.sentences + " sentences · " + s.readingMinutes + " min read · " + s.avgSentence + " words per sentence";
  $("keywords").replaceChildren(...keywords(text).map((k) => Object.assign(document.createElement("li"), { textContent: k.word + " (" + k.count + ")" })));
  const e = extractEntities(text);
  const money = new Intl.NumberFormat("en-US", { style: "currency", currency: "USD" });
  const lines = [...e.emails.map((x) => "Email: " + x), ...e.dates.map((x) => "Date: " + x), ...e.amounts.map((x) => "Amount: " + money.format(x))];
  $("entities").replaceChildren(...(lines.length ? lines : ["No emails, dates or amounts found."]).map((t) => Object.assign(document.createElement("li"), { textContent: t })));
}
'''),
  sec(2, "status 'Analyzing with <name>…', aria-busy and a disabled button while waiting; render the summary, 'By <name>' and 'Sentiment: x (by <name>)'; on error show it in #status", '''
// Runs the AI part of the analysis.
async function analyze() {
  const providers = chooseProviders();
  const text = $("text").value;
  if (!text.trim()) {
    $("status").textContent = "Add some text first.";
    return;
  }
  $("status").textContent = "Analyzing with " + providers[0].name + "…";
  $("ai").setAttribute("aria-busy", "true");
  $("analyze").disabled = true;
  try {
    const result = await analyzeDocument(text, providers);
    $("summary").textContent = result.summary.text;
    $("summary-by").textContent = "By " + result.summary.by;
    $("sentiment").textContent = "Sentiment: " + result.sentiment.text + " (by " + result.sentiment.by + ")";
    renderCheck(result);
    $("status").textContent = "Done.";
  } catch (error) {
    $("status").textContent = error.message;
  } finally {
    $("ai").setAttribute("aria-busy", "false");
    $("analyze").disabled = false;
  }
}
'''),
  sec(2, "the Analyze button sets ready = analyze(); disable the practice option when practiceAvailable is false", '''
// Buttons and provider controls.
function bindAnalyze() {
  $("analyze").addEventListener("click", () => {
    ready = analyze();
  });
  if (!practiceAvailable) $("provider").querySelector("[value=practice]").disabled = true;
}
'''),
  sec(3, "[selected provider (wrapped to throw 'AI service unavailable (simulated).' when #outage is checked), then the fixture as the fallback]", '''
// The providers to try, in order.
function chooseProviders() {
  let first = $("provider").value === "practice" && practiceAvailable ? practice : fixture;
  if ($("outage").checked) {
    const real = first;
    first = { name: real.name, complete: async () => { throw new Error("AI service unavailable (simulated)."); } };
  }
  return first === fixture ? [fixture] : [first, fixture];
}
''', ret="[fixture]"),
  sec(3, "#summary-check: 'Checked: every number and email appears in the document.' (class ok) or 'Check failed: …' (class warn); add 'Used <by> after: <failures>' to #summary-by when there were failures", '''
// Shows the verification and any fallback.
function renderCheck(result) {
  const c = result.summary.check;
  $("summary-check").className = c.ok ? "ok" : "warn";
  $("summary-check").textContent = c.ok ? "Checked: every number and email appears in the document." : "Check failed: " + c.problems.join(" ");
  const failures = result.summary.failures.map((f) => f.replace(/^[^:]+: /, ""));
  if (failures.length) $("summary-by").textContent = "Used " + result.summary.by + " after: " + failures.join("; ");
}
'''),
  sec(0, "", '''
bindDocuments();
bindAnalyze();
renderLocal();
ready = analyze();
'''),
 ],
 tests=[
  dict(stage=1, name="Sentences and stats", kind="value", expr="[splitSentences('One. Two? Version 3.5 is out! Done'), wordStats(DOCUMENTS[0].text), wordStats('')]", expect=[["One.", "Two?", "Version 3.5 is out!", "Done"], {"words": 45, "sentences": 5, "readingMinutes": 1, "avgSentence": 9}, {"words": 0, "sentences": 0, "readingMinutes": 0, "avgSentence": 0}]),
  dict(stage=1, name="Keywords", kind="value", expr="[keywords(DOCUMENTS[0].text, 3), keywords(DOCUMENTS[2].text, 2)]", expect=[[{"word": "onboarding", "count": 3}, {"word": "pilot", "count": 3}, {"word": "approved", "count": 1}], [{"word": "search", "count": 3}, {"word": "sync", "count": 3}]]),
  dict(stage=1, name="Entities", kind="value", expr="[extractEntities(DOCUMENTS[1].text), extractEntities('Pay $1,200.50 to a.b@example.co.uk by 2026-01-31.')]", expect=[{"emails": ["ken@example.com"], "dates": ["2026-02-02"], "amounts": [89.99]}, {"emails": ["a.b@example.co.uk"], "dates": ["2026-01-31"], "amounts": [1200.5]}]),
  dict(stage=2, name="Prompts are trimmed at a word", kind="value", expr="[buildPrompt('summarize', '  Short   text. '), buildPrompt('summarize', 'alpha beta gamma delta', 14)]", expect=["summarize: Short text.", "summarize: alpha beta …"]),
  dict(stage=2, name="The fixture provider", kind="value", expr="await (async () => { const f = createFixtureProvider(); let err = ''; try { await f.complete('translate', 'x'); } catch (e) { err = e.message; } return [await f.complete('summarize', DOCUMENTS[1].text), await f.complete('classify', DOCUMENTS[1].text), await f.complete('classify', DOCUMENTS[2].text), await f.complete('classify', 'The meeting is on Monday.'), await f.complete('tags', DOCUMENTS[0].text), err]; })()", expect=["My order arrived late and the desk lamp was broken.", "negative", "positive", "neutral", "Tags: onboarding, pilot, approved", "The fixture cannot do translate."]),
  dict(stage=2, name="The practice AI provider sends a proper request", kind="value", expr="await (async () => { const calls = []; const fake = async (url, init) => { calls.push([url, init.method, init.headers.Authorization, JSON.parse(init.body).prompt]); return { ok: true, status: 200, json: async () => ({ reply: 'A summary.' }) }; }; const p = createPracticeAiProvider({ fetchFn: fake }); const reply = await p.complete('summarize', 'Hello there.'); const failing = createPracticeAiProvider({ fetchFn: async () => ({ ok: false, status: 429, json: async () => ({ error: 'Rate limit' }) }) }); let err = ''; try { await failing.complete('classify', 'x'); } catch (e) { err = e.message; } return [reply, calls, err]; })()", expect=["A summary.", [["https://api.example.com/ai/chat", "POST", "Bearer demo-ai-key", "summarize: Hello there."]], "AI request failed (429): Rate limit"]),
  dict(stage=2, name="Fallback across providers", kind="value", expr="await (async () => { const down = { name: 'Down', complete: async () => { throw new Error('offline'); } }; const r = await runTask([down, createFixtureProvider()], 'classify', 'great work'); let err = ''; try { await runTask([down], 'classify', 'x'); } catch (e) { err = e.message; } return [r, err]; })()", expect=[{"text": "positive", "by": "Offline fixture", "failures": ["Down: offline"]}, "No provider could answer: Down: offline"]),
  dict(stage=3, name="Verifying summaries", kind="value", expr="[verifySummary('The pilot budget is $4,500 and ends 2026-04-30.', DOCUMENTS[0].text), verifySummary('The pilot budget is $5,000. Ask lee@example.com.', DOCUMENTS[0].text), verifySummary('', 'abc'), verifySummary('a much longer text', 'short')]", expect=[{"ok": True, "problems": []}, {"ok": False, "problems": ["Number 5000 is not in the document.", "Email lee@example.com is not in the document."]}, {"ok": False, "problems": ["Summary is empty."]}, {"ok": False, "problems": ["Summary is longer than the document."]}]),
  dict(stage=3, name="The full analysis", kind="value", expr="await (async () => { const r = await analyzeDocument(DOCUMENTS[0].text, [createFixtureProvider()]); return [r.summary.text, r.summary.check.ok, r.sentiment.text, r.stats.words, r.entities.amounts]; })()", expect=["The design review on 2026-03-12 approved the new onboarding flow.", True, "positive", 45, [4500]]),
 ],
 ui=[
  dict(stage=1, name="Local analysis on load", kind="check", code="const chips = [...document.querySelectorAll('#keywords li')].map((li) => li.textContent); const facts = [...document.querySelectorAll('#entities li')].map((li) => li.textContent); return document.querySelector('#stats').textContent === '45 words · 5 sentences · 1 min read · 9 words per sentence' && chips[0] === 'onboarding (3)' && facts.join('|') === 'Email: mira@example.com|Date: 2026-03-12|Date: 2026-04-30|Amount: $4,500.00'", expectText="stats, 'onboarding (3)' and four facts"),
  dict(stage=1, name="Switching documents", kind="check", code="const select = document.querySelector('#doc'); select.value = 'complaint'; select.dispatchEvent(new Event('change')); const facts = [...document.querySelectorAll('#entities li')].map((li) => li.textContent).join('|'); select.value = 'notes'; select.dispatchEvent(new Event('change')); return facts === 'Email: ken@example.com|Date: 2026-02-02|Amount: $89.99'", expectText="the complaint's facts"),
  dict(stage=2, name="The AI summary names its provider", kind="check", code="await ready; return document.querySelector('#summary').textContent === 'The design review on 2026-03-12 approved the new onboarding flow.' && document.querySelector('#summary-by').textContent === 'By Offline fixture' && document.querySelector('#sentiment').textContent === 'Sentiment: positive (by Offline fixture)' && document.querySelector('#status').textContent === 'Done.' && document.querySelector('#ai').getAttribute('aria-busy') === 'false'", expectText="'By Offline fixture'"),
  dict(stage=3, name="The summary is checked", kind="check", code="await ready; return document.querySelector('#summary-check').textContent === 'Checked: every number and email appears in the document.' && document.querySelector('#summary-check').className === 'ok'", expectText="'Checked: every number and email appears in the document.'"),
  dict(stage=3, name="An outage falls back to the fixture", kind="check", code="document.querySelector('#outage').checked = true; document.querySelector('#analyze').click(); const busy = document.querySelector('#analyze').disabled; await ready; document.querySelector('#outage').checked = false; return busy && document.querySelector('#summary-by').textContent === 'Used Offline fixture after: AI service unavailable (simulated).' && document.querySelector('#summary').textContent.startsWith('The design review')", expectText="'Used Offline fixture after: AI service unavailable (simulated).'"),
 ],
 stages=[
  dict(n=1, slug="local-analysis", title="Local analysis first", lessons=["lesson-140", "lesson-129"], goal="Compute everything that does not need AI: counts, keywords and facts.", concepts=["features that work without AI", "regular expressions", "frequency counts"],
       steps=["Read DOCUMENTS.", "Implement splitSentences, wordStats, keywords and extractEntities.", "Implement bindDocuments and renderLocal.", "Run the tests."]),
  dict(n=2, slug="providers-and-fallback", title="Providers and fallback", lessons=["lesson-134", "lesson-137", "lesson-140"], goal="Call AI through injected providers and fall back when one fails.", concepts=["dependency injection", "one interface, two providers", "fallback chains", "loading states"],
       steps=["Implement buildPrompt, createFixtureProvider, createPracticeAiProvider, runTask and analyzeDocument.", "Implement analyze and bindAnalyze.", "Analyze a document.", "Run the tests."]),
  dict(n=3, slug="verify-and-recover", title="Verify and recover", lessons=["lesson-138", "lesson-135"], goal="Check AI output against the source and show recovery to the user.", concepts=["verifying AI output", "error boundaries", "honest labels"],
       steps=["Implement verifySummary.", "Implement chooseProviders and renderCheck.", "Turn on the outage switch and analyze.", "Run all the tests."]),
 ],
 troubleshooting=[("The practice AI option is disabled.", "It only works on the academy website, where the sandbox answers https://api.example.com. The fixture works everywhere."), ("A 429 error after a few clicks.", "The practice AI allows five requests per run; runTask falls back to the fixture."), ("A correct summary fails the check.", "Compare numbers without commas: $4,500 and 4500 are the same number.")],
 extensions=["Add a 'tags' panel that uses runTask(…, 'tags').", "Cache AI results per document text so repeated clicks make no request.", "Show the check problems next to the words they refer to."],
 prompts=prompts("AI-Assisted Document Analysis", "explain why the provider is injected instead of calling fetch inside analyzeDocument.", "check verifySummary for cases it would wrongly accept.", "add a provider that calls my own server endpoint instead of the practice AI."),
 sampleData={"documents.json": DOCS},
 demo="document.querySelector('#analyze').click();",
)

# ---------------------------------------------------------------- Project 54
DIFF = r'''diff --git a/src/cart.js b/src/cart.js
--- a/src/cart.js
+++ b/src/cart.js
@@ -10,3 +10,10 @@ function total(items) {
   const subtotal = items.reduce((s, i) => s + i.price * i.qty, 0);
-  return subtotal;
+  console.log("subtotal", subtotal);
+  return applyDiscount(subtotal, currentCode);
 }
+
+function applyDiscount(amount, code) {
+  if (code == "SAVE10") return amount * 0.9;
+  // TODO: support more codes
+  return amount;
+}
diff --git a/src/api.js b/src/api.js
--- a/src/api.js
+++ b/src/api.js
@@ -1,4 +1,6 @@
 const BASE = "https://api.example.com";
+const API_KEY = "demo-123-not-real";
+
 export async function getCodes() {
-  return fetch(BASE + "/codes");
+  return fetch(BASE + "/codes", { headers: { "x-key": API_KEY } });
 }
diff --git a/src/view.js b/src/view.js
--- a/src/view.js
+++ b/src/view.js
@@ -20,2 +20,4 @@ export function showTotal(el, total) {
-  el.textContent = total.toFixed(2);
+  el.innerHTML = "<b>" + total.toFixed(2) + "</b>";
+  const note = document.querySelector("#note");
+  note.innerHTML = params.get("msg");
 }
'''

P54 = dict(
 number=54, level=6, appTitle="Code Review Dashboard", logicFile="review.js",
 logicIntro="a small code reviewer: a unified-diff parser, review rules made by a factory, findings sorted by severity, a risk score, dismissals that need a reason and a review decision written as Markdown.",
 appIntro="draws the changed files, the code with its findings, the filterable findings table, the risk meter and the decision. You write this file.",
 summary="Review a fictional pull request: the dashboard parses a unified diff, runs review rules over the added lines (debug output, loose equality, TODOs, secrets, innerHTML), scores the risk, lets you dismiss findings with a reason and writes the review decision as Markdown ready to paste.",
 problem="Reviews go faster when the routine checks are automatic and the reviewer can focus on design. That needs a parser that knows which line number each added line will have, rules that are easy to add, a score that ranks pull requests by risk, and a record of why a finding was dismissed. It is also a reminder that AI-written and human-written code get the same review.",
 scope=SCOPE6 + " The diff and its 'key' are fictional; nothing is fetched.",
 requirements=["Parse files, hunks, added lines (with their new line numbers) and removed lines from a unified diff.", "Rules are made by one factory and run only on added lines.", "Findings are sorted errors first, then warnings, then notes, then by file and line.", "Risk = 10 per error + 3 per warning + 1 per note + 1 per 50 added lines, capped at 100: low under 10, medium under 30, high otherwise.", "Dismissing a finding needs a reason of at least 5 characters; dismissals are saved.", "The decision is Request changes with open errors, Comment with open warnings, otherwise Approve, and is written as Markdown."],
 userStories=["As a reviewer, I want the routine problems listed with their line numbers.", "As a reviewer, I want to dismiss a false alarm and say why.", "As a lead, I want a risk score to decide which pull request to review first."],
 acceptance=["The dashboard shows '3 files · +14 −3' and 'Risk 37/100 (high)'.", "src/api.js:2 is flagged 'Possible secret in code.'", "The decision is 'Request changes: 3 errors must be fixed.'", "Dismissing without a reason shows 'Explain why this finding can be dismissed (5+ characters).'"],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Files, code view, findings, risk, decision."}, {"name": "Review engine", "file": "review.js", "role": "Diff parser, rules, scoring, decisions. Your work."}, {"name": "View", "file": "app.js", "role": "Renders and handles filter, file and dismiss events. Your work."}],
 flow="DIFF → parseDiff → files · reviewDiff(files, RULES) → findings → riskScore · dismiss(id, reason) → openFindings → decide → reviewMarkdown",
 html='''
<main class="app wide">
  <h1>Code Review: Add discount codes</h1>
  <p id="diff-stats"></p>
  <p><label for="risk">Risk</label> <meter id="risk" min="0" max="100" low="10" high="30" optimum="0"></meter> <span id="risk-text"></span></p>
  <div class="split">
    <nav aria-label="Changed files"><ul id="files" class="list"></ul></nav>
    <pre id="code" tabindex="0" aria-label="Added lines"></pre>
  </div>
  <h2>Findings</h2>
  <div class="row">
    <div class="field"><label for="filter">Show</label><select id="filter"><option value="all">All</option><option value="error">Errors</option><option value="warning">Warnings</option><option value="info">Notes</option></select></div>
    <div class="field" style="flex:1"><label for="reason">Reason for dismissing</label><input id="reason" autocomplete="off" aria-describedby="dismiss-error"></div>
  </div>
  <p id="dismiss-error" class="error" role="alert"></p>
  <table class="data">
    <thead><tr><th scope="col">Severity</th><th scope="col">Where</th><th scope="col">Finding</th><th scope="col"><span class="sr-only">Action</span></th></tr></thead>
    <tbody id="findings"></tbody>
  </table>
  <h2>Decision</h2>
  <p id="decision" role="status"></p>
  <label for="markdown">Review comment (Markdown)</label>
  <textarea id="markdown" rows="8" readonly></textarea>
</main>
''',
 css=".app.wide { max-width: 960px; }\n.split { display: grid; grid-template-columns: minmax(160px, 220px) 1fr; gap: 12px; }\n@media (max-width: 640px) { .split { grid-template-columns: 1fr; } }\npre#code { background: #0f1720; color: #e6edf3; padding: 10px; border-radius: 8px; overflow: auto; min-height: 120px; }\n.sev { border-radius: 99px; padding: 1px 8px; font-size: 0.85rem; }\n.sev-error { background: #fde2e2; color: #8a1010; }\n.sev-warning { background: #fff1d6; color: #7a4a00; }\n.sev-info { background: #e3ecfb; color: #1d4380; }\ntable.data { border-collapse: collapse; width: 100%; }\ntable.data td, table.data th { border-bottom: 1px solid #dde2ea; padding: 6px; text-align: left; }\n.error { color: #b00020; }\n.sr-only { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }\ntextarea { width: 100%; font-family: ui-monospace, monospace; }\n[aria-current=true] { font-weight: 700; }",
 logic=[
  sec(0, "", '''
// A fictional pull request as a unified diff. The "key" in it is not a real secret.
const DIFF = %s;
const SEVERITY_ORDER = { error: 0, warning: 1, info: 2 };
const POINTS = { error: 10, warning: 3, info: 1 };
''' % _json.dumps(DIFF)),
  sec(1, "for each '+++ b/<file>' start a file; '@@ -a,b +c,d @@' sets the new line number to c; '+' lines are added { line, text } (line++), ' ' lines just line++, '-' lines count as removed", r'''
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
''', ret="[]"),
  sec(1, "{ files, added, removed } totals", r'''
// Totals for the whole diff.
function diffStats(files) {
  return { files: files.length, added: files.reduce((s, f) => s + f.added.length, 0), removed: files.reduce((s, f) => s + f.removed, 0) };
}
''', ret="{ files: 0, added: 0, removed: 0 }"),
  sec(2, "return { id, severity, message, check(text) } where check tests the pattern", r'''
// Factory for review rules.
function createRule(id, severity, pattern, message) {
  return { id, severity, message, check: (text) => pattern.test(text) };
}
''', ret="{ id, severity, message, check: () => false }"),
  sec(0, "", r'''
const RULES = [
  createRule("console-log", "warning", /console\.log\(/, "Remove debugging output."),
  createRule("loose-equality", "warning", /[^=!<>]==[^=]/, "Use === instead of ==."),
  createRule("todo", "info", /\bTODO\b/, "Unfinished work marked TODO."),
  createRule("secret", "error", /(api[_-]?key|secret|password|token)\s*[:=]\s*["'][^"']+["']/i, "Possible secret in code."),
  createRule("inner-html", "error", /\.innerHTML\s*=/, "innerHTML with data can allow XSS; use textContent."),
  createRule("eval", "error", /\beval\(/, "Never eval text."),
];
'''),
  sec(2, "check every added line with every rule; finding = { id: 'file:line:rule', file, line, rule, severity, message, text (trimmed) }; sort by severity, file, line", r'''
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
''', ret="[]"),
  sec(2, "score = POINTS per finding + floor(added / 50), at most 100; level low (< 10), medium (< 30) or high", r'''
// How risky is this change?
function riskScore(findings, stats) {
  const score = Math.min(100, findings.reduce((s, f) => s + POINTS[f.severity], 0) + Math.floor(stats.added / 50));
  return { score, level: score < 10 ? "low" : score < 30 ? "medium" : "high" };
}
''', ret="{ score: 0, level: 'low' }"),
  sec(3, "reason shorter than 5 characters (trimmed) → throw Error('Explain why this finding can be dismissed (5+ characters).'); otherwise a new object with dismissed[id] = reason", r'''
// Records a dismissal (pure).
function dismiss(dismissed, id, reason) {
  if (String(reason || "").trim().length < 5) throw new Error("Explain why this finding can be dismissed (5+ characters).");
  return { ...dismissed, [id]: String(reason).trim() };
}
''', ret="dismissed"),
  sec(3, "the findings whose id is not in dismissed", r'''
// Findings still open.
function openFindings(findings, dismissed) {
  return findings.filter((f) => !Object.hasOwn(dismissed, f.id));
}
''', ret="findings"),
  sec(3, "{ decision, reason }: errors → 'Request changes' / 'n errors must be fixed.'; warnings → 'Comment' / 'n warnings to consider.'; else 'Approve' / 'n notes.' or 'No open findings.' (singular for 1)", r'''
// The review decision.
function decide(open) {
  const count = (sev) => open.filter((f) => f.severity === sev).length;
  const words = (n, one) => n + " " + one + (n === 1 ? "" : "s");
  if (count("error")) return { decision: "Request changes", reason: words(count("error"), "error") + " must be fixed." };
  if (count("warning")) return { decision: "Comment", reason: words(count("warning"), "warning") + " to consider." };
  return { decision: "Approve", reason: open.length ? words(open.length, "note") + "." : "No open findings." };
}
''', ret="{ decision: '', reason: '' }"),
  sec(3, "'## Review: <decision>', blank line, reason, then '- **file:line** (severity) message' per open finding", r'''
// The review as Markdown.
function reviewMarkdown(open, result) {
  const lines = ["## Review: " + result.decision, "", result.reason];
  if (open.length) lines.push("", ...open.map((f) => "- **" + f.file + ":" + f.line + "** (" + f.severity + ") " + f.message));
  return lines.join("\n");
}
''', ret='""'),
 ],
 app=[
  sec(0, "", '''
const KEY = "jspa-review-dismissed";
const $ = (id) => document.querySelector("#" + id);
const files = parseDiff(DIFF);
const findings = reviewDiff(files, RULES);
let dismissed = loadDismissed();
let selected = files[0] ? files[0].file : null;
'''),
  sec(1, "#diff-stats '3 files · +14 −3'; a button per file 'src/cart.js +8 −1' (data-file, aria-current on the selected one)", '''
// The changed files.
function renderFiles() {
  const s = diffStats(files);
  $("diff-stats").textContent = s.files + " files · +" + s.added + " −" + s.removed;
  $("files").replaceChildren(...files.map((f) => {
    const li = document.createElement("li");
    const b = Object.assign(document.createElement("button"), { type: "button", textContent: f.file + " +" + f.added.length + " −" + f.removed });
    b.dataset.file = f.file;
    b.setAttribute("aria-current", String(f.file === selected));
    li.append(b);
    return li;
  }));
}
'''),
  sec(1, "#code: one line per added line 'nn + text', followed by '    ↳ severity: message' for each open finding on that line", '''
// The added lines of the selected file, with findings under them.
function renderCode() {
  const f = files.find((x) => x.file === selected);
  if (!f) return;
  const open = openFindings(findings, dismissed);
  const out = [];
  for (const a of f.added) {
    out.push(String(a.line).padStart(3) + " + " + a.text);
    for (const x of open.filter((x) => x.file === f.file && x.line === a.line)) out.push("    ↳ " + x.severity + ": " + x.message);
  }
  $("code").textContent = out.join("\\n");
}
'''),
  sec(2, "rows for the open findings that match #filter: severity badge, 'file:line', message, and a Dismiss button (data-dismiss = id, aria-label names the location)", '''
// The findings table.
function renderFindings() {
  const filter = $("filter").value;
  const open = openFindings(findings, dismissed).filter((f) => filter === "all" || f.severity === filter);
  $("findings").replaceChildren(...open.map((f) => {
    const tr = document.createElement("tr");
    tr.dataset.id = f.id;
    const badge = Object.assign(document.createElement("span"), { className: "sev sev-" + f.severity, textContent: f.severity });
    const b = Object.assign(document.createElement("button"), { type: "button", textContent: "Dismiss" });
    b.dataset.dismiss = f.id;
    b.setAttribute("aria-label", "Dismiss " + f.file + ":" + f.line);
    const cells = [badge, f.file + ":" + f.line, f.message, b].map((v) => {
      const td = document.createElement("td");
      td.append(v);
      return td;
    });
    tr.append(...cells);
    return tr;
  }));
}
'''),
  sec(2, "#risk value and #risk-text 'Risk 37/100 (high)' from the open findings", '''
// The risk meter.
function renderRisk() {
  const r = riskScore(openFindings(findings, dismissed), diffStats(files));
  $("risk").value = r.score;
  $("risk-text").textContent = "Risk " + r.score + "/100 (" + r.level + ")";
}
'''),
  sec(2, "file buttons change selected; the filter re-renders the table", '''
// File and filter events.
function bindView() {
  $("files").addEventListener("click", (event) => {
    const b = event.target.closest("[data-file]");
    if (!b) return;
    selected = b.dataset.file;
    render();
  });
  $("filter").addEventListener("change", renderFindings);
}
'''),
  sec(3, "Dismiss: dismiss(dismissed, id, #reason value) in try/catch; errors go to #dismiss-error and focus #reason; success clears the reason, saves and re-renders", '''
// Dismissing findings.
function bindDismiss() {
  $("findings").addEventListener("click", (event) => {
    const b = event.target.closest("[data-dismiss]");
    if (!b) return;
    try {
      dismissed = dismiss(dismissed, b.dataset.dismiss, $("reason").value);
    } catch (error) {
      $("dismiss-error").textContent = error.message;
      $("reason").focus();
      return;
    }
    $("dismiss-error").textContent = "";
    $("reason").value = "";
    localStorage.setItem(KEY, JSON.stringify(dismissed));
    render();
  });
}
'''),
  sec(3, "#decision 'Request changes: 3 errors must be fixed.'; #markdown gets reviewMarkdown", '''
// The decision and the Markdown comment.
function renderDecision() {
  const open = openFindings(findings, dismissed);
  const result = decide(open);
  $("decision").textContent = result.decision + ": " + result.reason;
  $("markdown").value = reviewMarkdown(open, result);
}
'''),
  sec(3, "parse KEY in try/catch; keep it only when it is a plain object of strings; otherwise {}", '''
// Loads saved dismissals.
function loadDismissed() {
  try {
    const d = JSON.parse(localStorage.getItem(KEY));
    return d && typeof d === "object" && !Array.isArray(d) && Object.values(d).every((v) => typeof v === "string") ? d : {};
  } catch (e) {
    return {};
  }
}
''', ret="{}"),
  sec(0, "", '''
function render() {
  renderFiles();
  renderCode();
  renderFindings();
  renderRisk();
  renderDecision();
}
bindView();
bindDismiss();
render();
'''),
 ],
 tests=[
  dict(stage=1, name="Parsing the diff", kind="value", expr="(() => { const f = parseDiff(DIFF); return [f.map((x) => x.file + ' +' + x.added.length + ' -' + x.removed), f[0].added.map((a) => a.line), f[1].added[0]]; })()", expect=[["src/cart.js +8 -1", "src/api.js +3 -1", "src/view.js +3 -1"], [11, 12, 14, 15, 16, 17, 18, 19], {"line": 2, "text": "const API_KEY = \"demo-123-not-real\";"}]),
  dict(stage=1, name="Totals", kind="value", expr="[diffStats(parseDiff(DIFF)), diffStats(parseDiff('')), parseDiff('+++ b/a.js\\n@@ -0,0 +1,2 @@\\n+one\\n+two')[0].added]", expect=[{"files": 3, "added": 14, "removed": 3}, {"files": 0, "added": 0, "removed": 0}, [{"line": 1, "text": "one"}, {"line": 2, "text": "two"}]]),
  dict(stage=2, name="The rule factory", kind="value", expr="(() => { const r = createRule('x', 'info', /foo/, 'Found foo.'); return [r.id, r.severity, r.message, r.check('a foo b'), r.check('bar'), RULES.find((x) => x.id === 'loose-equality').check('if (a === b)'), RULES.find((x) => x.id === 'loose-equality').check('if (a == b)')]; })()", expect=["x", "info", "Found foo.", True, False, False, True]),
  dict(stage=2, name="Findings in order", kind="value", expr="reviewDiff(parseDiff(DIFF), RULES).map((f) => f.id)", expect=["src/api.js:2:secret", "src/view.js:20:inner-html", "src/view.js:22:inner-html", "src/cart.js:11:console-log", "src/cart.js:16:loose-equality", "src/cart.js:17:todo"]),
  dict(stage=2, name="Risk", kind="value", expr="(() => { const files = parseDiff(DIFF); const f = reviewDiff(files, RULES); return [riskScore(f, diffStats(files)), riskScore(f.filter((x) => x.severity !== 'error'), diffStats(files)), riskScore([], { added: 120 }), riskScore(Array(12).fill({ severity: 'error' }), { added: 0 })]; })()", expect=[{"score": 37, "level": "high"}, {"score": 7, "level": "low"}, {"score": 2, "level": "low"}, {"score": 100, "level": "high"}]),
  dict(stage=3, name="Dismissals need a reason", kind="value", expr="(() => { const d0 = {}; let err = ''; try { dismiss(d0, 'a', ' ok '); } catch (e) { err = e.message; } const d1 = dismiss(d0, 'a', ' Test fixture only '); return [err, d1, d0]; })()", expect=["Explain why this finding can be dismissed (5+ characters).", {"a": "Test fixture only"}, {}]),
  dict(stage=3, name="Decisions", kind="value", expr="(() => { const f = reviewDiff(parseDiff(DIFF), RULES); const noErrors = f.filter((x) => x.severity !== 'error'); const notes = f.filter((x) => x.severity === 'info'); return [decide(f), decide(noErrors), decide(notes), decide([]), openFindings(f, { [f[0].id]: 'reason' }).length]; })()", expect=[{"decision": "Request changes", "reason": "3 errors must be fixed."}, {"decision": "Comment", "reason": "2 warnings to consider."}, {"decision": "Approve", "reason": "1 note."}, {"decision": "Approve", "reason": "No open findings."}, 5]),
  dict(stage=3, name="Markdown", kind="value", expr="(() => { const f = reviewDiff(parseDiff(DIFF), RULES).filter((x) => x.severity === 'warning'); return [reviewMarkdown(f, decide(f)), reviewMarkdown([], decide([]))]; })()", expect=["## Review: Comment\n\n2 warnings to consider.\n\n- **src/cart.js:11** (warning) Remove debugging output.\n- **src/cart.js:16** (warning) Use === instead of ==.", "## Review: Approve\n\nNo open findings."]),
 ],
 ui=[
  dict(stage=1, name="Files and code", kind="check", code="const buttons = [...document.querySelectorAll('#files button')]; return document.querySelector('#diff-stats').textContent === '3 files · +14 −3' && buttons.map((b) => b.textContent).join('|') === 'src/cart.js +8 −1|src/api.js +3 −1|src/view.js +3 −1' && buttons[0].getAttribute('aria-current') === 'true' && document.querySelector('#code').textContent.split('\\n')[0] === ' 11 +   console.log(\"subtotal\", subtotal);'", expectText="'3 files · +14 −3'"),
  dict(stage=2, name="Findings, filter and risk", kind="check", code="const rows = document.querySelectorAll('#findings tr'); const first = rows[0].cells; const filter = document.querySelector('#filter'); filter.value = 'warning'; filter.dispatchEvent(new Event('change')); const warnings = document.querySelectorAll('#findings tr').length; filter.value = 'all'; filter.dispatchEvent(new Event('change')); return rows.length === 6 && first[1].textContent === 'src/api.js:2' && first[2].textContent === 'Possible secret in code.' && warnings === 2 && document.querySelector('#risk-text').textContent === 'Risk 37/100 (high)' && document.querySelector('#code').textContent.includes('↳ warning: Remove debugging output.')", expectText="6 findings, 2 warnings, 'Risk 37/100 (high)'"),
  dict(stage=2, name="Choosing a file", kind="check", code="document.querySelector('[data-file=\"src/view.js\"]').click(); const code = document.querySelector('#code').textContent; document.querySelector('[data-file=\"src/cart.js\"]').click(); return code.startsWith(' 20 +   el.innerHTML') && code.includes('↳ error: innerHTML with data can allow XSS; use textContent.')", expectText="view.js lines with the XSS finding"),
  dict(stage=3, name="Dismissing needs a reason", kind="check", code="const b = document.querySelector('[data-dismiss=\"src/api.js:2:secret\"]'); b.click(); const msg = document.querySelector('#dismiss-error').textContent; return msg === 'Explain why this finding can be dismissed (5+ characters).' && document.activeElement === document.querySelector('#reason') && document.querySelector('#decision').textContent === 'Request changes: 3 errors must be fixed.'", expectText="the reason message"),
  dict(stage=3, name="Dismissals change the decision", kind="check", code="for (const id of ['src/api.js:2:secret', 'src/view.js:20:inner-html', 'src/view.js:22:inner-html']) { document.querySelector('#reason').value = 'Covered in the security ticket'; document.querySelector('[data-dismiss=\"' + id + '\"]').click(); } return document.querySelectorAll('#findings tr').length === 3 && document.querySelector('#decision').textContent === 'Comment: 2 warnings to consider.' && document.querySelector('#risk-text').textContent === 'Risk 7/100 (low)' && document.querySelector('#markdown').value.startsWith('## Review: Comment') && Object.keys(JSON.parse(localStorage.getItem('jspa-review-dismissed'))).length === 3", expectText="'Comment: 2 warnings to consider.'"),
 ],
 stages=[
  dict(n=1, slug="parse-the-diff", title="Parse the diff", lessons=["lesson-129", "lesson-138"], goal="Turn a unified diff into files and numbered added lines.", concepts=["line-by-line parsing", "line numbers in hunks", "data modelling"],
       steps=["Read DIFF and find the +++ and @@ lines.", "Implement parseDiff and diffStats.", "Implement renderFiles and renderCode.", "Run the tests."]),
  dict(n=2, slug="rules-and-risk", title="Rules and risk", lessons=["lesson-132", "lesson-138"], goal="Run review rules made by a factory and score the risk.", concepts=["factory functions", "rule lists", "multi-key sorting", "scores and thresholds"],
       steps=["Implement createRule, reviewDiff and riskScore.", "Implement renderFindings, renderRisk and bindView.", "Filter the findings and switch files.", "Run the tests."]),
  dict(n=3, slug="decide", title="Dismiss and decide", lessons=["lesson-127", "lesson-145"], goal="Record dismissals with reasons and write the review decision.", concepts=["audit trails", "decision rules", "Markdown output"],
       steps=["Implement dismiss, openFindings, decide and reviewMarkdown.", "Implement bindDismiss, renderDecision and loadDismissed.", "Dismiss the errors with a reason.", "Run all the tests."]),
 ],
 troubleshooting=[("Line numbers are off by one.", "Only '+' and ' ' lines move the new-file line number; '-' lines do not."), ("'===' is flagged as loose equality.", "The pattern must refuse a third '=' on either side."), ("Dismissals disappear after a reload.", "Save the dismissed object after every change and validate it when loading.")],
 extensions=["Add a rule for var declarations.", "Paste any diff into a textarea and review it.", "Export the findings as JSON for a CI job."],
 prompts=prompts("Code Review Dashboard", "explain how parseDiff computes the new line numbers.", "check my review rules for false positives on lines like `a === b`.", "add a rule that flags functions longer than 40 added lines."),
 sampleData={"pull-request.diff": DIFF},
 demo="document.querySelector('[data-file=\"src/view.js\"]').click();",
)

# ---------------------------------------------------------------- Project 55
PLAN = [
  {"id": "brief", "title": "Write the brief", "days": 2, "owner": "Ana", "deps": [], "done": False},
  {"id": "design", "title": "Design the pages", "days": 4, "owner": "Raj", "deps": ["brief"], "done": False},
  {"id": "content", "title": "Write the content", "days": 3, "owner": "Ana", "deps": ["brief"], "done": False},
  {"id": "build", "title": "Build the site", "days": 5, "owner": "Raj", "deps": ["design"], "done": False},
  {"id": "review", "title": "Accessibility review", "days": 2, "owner": "Lee", "deps": ["build", "content"], "done": False},
  {"id": "launch", "title": "Launch", "days": 1, "owner": "Ana", "deps": ["review"], "done": False},
]

P55 = dict(
 number=55, level=6, appTitle="Project Management Application", logicFile="plan.js",
 logicIntro="project planning: dependency order with cycle detection, an earliest-start schedule, slack and the critical path, task status, progress and safe updates.",
 appIntro="draws the task order, the schedule table, the timeline chart, progress and the add-task form, and handles completing tasks. You write this file.",
 summary="Plan a fictional website launch: tasks with durations, owners and dependencies are put in a valid order, scheduled from a start date, drawn as a timeline with the critical path highlighted, and tracked to completion. Tasks cannot be finished before the work they depend on.",
 problem="A task list becomes a project plan once tasks depend on each other. The plan then needs a valid order (and a clear error for circular dependencies), dates that follow from durations, the chain of tasks that decides the end date, and rules that stop people from marking work done out of order. All of it is graph logic that can be tested without a page.",
 scope=SCOPE6,
 requirements=["Order tasks so that every task comes after its dependencies; report unknown dependencies and cycles ('Dependency cycle: a → b → a').", "Schedule each task to start when its last dependency ends, from a start date.", "Compute slack for each task; zero-slack tasks form the critical path and decide the end date.", "Status is done, ready (all dependencies done) or blocked.", "A task can be completed only after its dependencies, and reopened only when nothing after it is done.", "New tasks are validated (title, 1–60 whole days, known dependencies); the plan is saved."],
 userStories=["As a project lead, I want to see which tasks decide the launch date.", "As a team member, I want to know which tasks I can start now.", "As a lead, I want a clear error when the plan cannot be ordered."],
 acceptance=["The plan shows 'Critical path: Write the brief → Design the pages → Build the site → Accessibility review → Launch · 14 days · ends 15 Mar 2026'.", "Write the content shows '6 days' of slack.", "Completing Launch first shows 'Finish Accessibility review first.'", "After completing Write the brief, progress is 12% and Design the pages is ready."],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Order list, schedule table, timeline, progress, form."}, {"name": "Planning logic", "file": "plan.js", "role": "Graph order, schedule, critical path, status, validation. Your work."}, {"name": "View", "file": "app.js", "role": "Renders the plan and forwards events. Your work."}],
 flow="tasks → topoSort (cycle check) → schedule(start date) → analyzeSchedule → slack + critical path → table + timeline · tick → toggleDone (dependency check) → save → render",
 html='''
<main class="app wide">
  <h1>Website Launch Plan</h1>
  <p id="summary" role="status"></p>
  <p id="plan-error" class="error" role="alert"></p>
  <div class="bar" id="progress" role="progressbar" aria-label="Plan progress" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0"><span></span></div>
  <p id="progress-text" class="small"></p>
  <h2>Order of work</h2>
  <ol id="order" class="list"></ol>
  <h2>Schedule</h2>
  <table class="data">
    <thead><tr><th scope="col">Done</th><th scope="col">Task</th><th scope="col">Owner</th><th scope="col">Dates</th><th scope="col">Slack</th><th scope="col">Status</th></tr></thead>
    <tbody id="schedule"></tbody>
  </table>
  <h2>Timeline</h2>
  <div id="gantt" class="gantt"></div>
  <form id="task-form" novalidate aria-describedby="form-errors">
    <fieldset>
      <legend>Add a task</legend>
      <div class="row">
        <div class="field" style="flex:1"><label for="task-title">Title</label><input id="task-title" autocomplete="off"></div>
        <div class="field"><label for="task-owner">Owner</label><input id="task-owner" autocomplete="off"></div>
        <div class="field"><label for="task-days">Days</label><input id="task-days" type="number" min="1" max="60"></div>
      </div>
      <fieldset id="task-deps"><legend>Starts after</legend></fieldset>
      <button type="submit">Add task</button>
    </fieldset>
    <ul id="form-errors" class="error" aria-live="polite"></ul>
  </form>
</main>
''',
 css=".app.wide { max-width: 960px; }\n.error { color: #b00020; }\ntable.data { border-collapse: collapse; width: 100%; }\ntable.data td, table.data th { border-bottom: 1px solid #dde2ea; padding: 6px; text-align: left; }\n.bar { height: 10px; background: #e7ebf3; border-radius: 99px; overflow: hidden; }\n.bar > span { display: block; height: 100%; width: 0; background: #1f7a3a; }\n.gantt { position: relative; border-left: 1px solid #c9d1dd; }\n.gantt-row { position: relative; height: 26px; margin: 4px 0; }\n.gantt-bar { position: absolute; top: 0; height: 100%; background: #6b8fd6; color: #fff; border-radius: 6px; font-size: 0.8rem; padding: 0 6px; white-space: nowrap; overflow: hidden; display: flex; align-items: center; }\n.gantt-bar.crit { background: #b4471f; }\n.gantt-bar.done { opacity: 0.55; }\n#task-deps label { margin-right: 10px; }",
 logic=[
  sec(0, "", '''
// A fictional plan: launching a community website.
const PLAN = %s;
const START = "2026-03-02";
// Adds days to an ISO date (UTC).
function addDays(iso, n) {
  const d = new Date(iso + "T00:00:00Z");
  d.setUTCDate(d.getUTCDate() + n);
  return d.toISOString().slice(0, 10);
}
''' % _json.dumps(PLAN, indent=2)),
  sec(1, "depth-first search from each task along deps, marking tasks active/done; meeting an active task returns the path like ['a', 'b', 'a']; otherwise null (unknown ids are skipped)", r'''
// Finds a dependency cycle, or returns null.
function findCycle(tasks) {
  const byId = new Map(tasks.map((t) => [t.id, t]));
  const state = new Map();
  const stack = [];
  function visit(id) {
    state.set(id, "active");
    stack.push(id);
    for (const d of byId.get(id).deps) {
      if (!byId.has(d)) continue;
      if (state.get(d) === "active") return [...stack.slice(stack.indexOf(d)), d];
      if (!state.has(d)) {
        const found = visit(d);
        if (found) return found;
      }
    }
    stack.pop();
    state.set(id, "done");
    return null;
  }
  for (const t of tasks) {
    if (!state.has(t.id)) {
      const found = visit(t.id);
      if (found) return found;
    }
  }
  return null;
}
''', ret="null"),
  sec(1, "throw for unknown deps ('Task \"x\" depends on unknown task \"y\".') and cycles ('Dependency cycle: a → b → a'); then repeatedly place, in list order, every task whose deps are placed", r'''
// Task ids in an order where every task comes after its dependencies.
function topoSort(tasks) {
  const ids = new Set(tasks.map((t) => t.id));
  for (const t of tasks) for (const d of t.deps) if (!ids.has(d)) throw new Error('Task "' + t.id + '" depends on unknown task "' + d + '".');
  const cycle = findCycle(tasks);
  if (cycle) throw new Error("Dependency cycle: " + cycle.join(" → "));
  const order = [];
  const placed = new Set();
  while (order.length < tasks.length) {
    for (const t of tasks) {
      if (!placed.has(t.id) && t.deps.every((d) => placed.has(d))) {
        order.push(t.id);
        placed.add(t.id);
      }
    }
  }
  return order;
}
''', ret="tasks.map((t) => t.id)"),
  sec(2, "in topoSort order: start = latest end of the deps (0 without deps), end = start + days; dates with addDays (endDate is the last working day: end - 1)", r'''
// Earliest-start schedule. Days are counted from startIso (day 0).
function schedule(tasks, startIso) {
  const byId = new Map(tasks.map((t) => [t.id, t]));
  const ends = {};
  return topoSort(tasks).map((id) => {
    const t = byId.get(id);
    const start = Math.max(0, ...t.deps.map((d) => ends[d]));
    ends[id] = start + t.days;
    return { id, title: t.title, start, end: ends[id], startDate: addDays(startIso, start), endDate: addDays(startIso, ends[id] - 1) };
  });
}
''', ret="[]"),
  sec(2, "finish = latest end; walk the schedule backwards: latest end = earliest latest-start of the tasks that depend on it (or finish); slack = latest start - start; critical = zero-slack ids in schedule order", r'''
// Slack per task and the critical path.
function analyzeSchedule(tasks) {
  const rows = schedule(tasks, START);
  const finish = Math.max(0, ...rows.map((r) => r.end));
  const byId = new Map(tasks.map((t) => [t.id, t]));
  const latestStart = {};
  for (const r of [...rows].reverse()) {
    const after = tasks.filter((t) => t.deps.includes(r.id)).map((t) => latestStart[t.id]);
    latestStart[r.id] = Math.min(finish, ...after) - byId.get(r.id).days;
  }
  const slack = Object.fromEntries(rows.map((r) => [r.id, latestStart[r.id] - r.start]));
  return { finish, slack, critical: rows.filter((r) => slack[r.id] === 0).map((r) => r.id) };
}
''', ret="{ finish: 0, slack: {}, critical: [] }"),
  sec(3, "'done' when done; 'ready' when every dep is done; otherwise 'blocked'", r'''
// The status of one task.
function statusOf(tasks, id) {
  const t = tasks.find((x) => x.id === id);
  if (t.done) return "done";
  return t.deps.every((d) => tasks.find((x) => x.id === d).done) ? "ready" : "blocked";
}
''', ret='""'),
  sec(3, "{ done, total, percent } where percent = done days / all days, rounded", r'''
// Progress, weighted by days.
function progress(tasks) {
  const all = tasks.reduce((s, t) => s + t.days, 0);
  const doneDays = tasks.filter((t) => t.done).reduce((s, t) => s + t.days, 0);
  return { done: tasks.filter((t) => t.done).length, total: tasks.length, percent: all ? Math.round((doneDays / all) * 100) : 0 };
}
''', ret="{ done: 0, total: tasks.length, percent: 0 }"),
  sec(3, "completing needs every dep done ('Finish <title> first.'); reopening needs no done task depending on it ('Reopen <title> first.'); return new tasks with done flipped", r'''
// Completes or reopens a task (pure). Throws when the order would break.
function toggleDone(tasks, id) {
  const t = tasks.find((x) => x.id === id);
  if (!t.done) {
    const waiting = t.deps.map((d) => tasks.find((x) => x.id === d)).find((d) => !d.done);
    if (waiting) throw new Error("Finish " + waiting.title + " first.");
  } else {
    const after = tasks.find((x) => x.done && x.deps.includes(id));
    if (after) throw new Error("Reopen " + after.title + " first.");
  }
  return tasks.map((x) => (x.id === id ? { ...x, done: !x.done } : x));
}
''', ret="tasks"),
  sec(3, "messages: 'Give the task a title.', 'Days must be a whole number from 1 to 60.', 'Unknown dependency \"x\".', 'A task called \"<title>\" already exists.'", r'''
// Checks a new task before it is added.
function validateNewTask(tasks, draft) {
  const errors = [];
  const title = String(draft.title || "").trim();
  if (!title) errors.push("Give the task a title.");
  else if (tasks.some((t) => t.title.toLowerCase() === title.toLowerCase())) errors.push('A task called "' + title + '" already exists.');
  if (!Number.isInteger(draft.days) || draft.days < 1 || draft.days > 60) errors.push("Days must be a whole number from 1 to 60.");
  for (const d of draft.deps || []) if (!tasks.some((t) => t.id === d)) errors.push('Unknown dependency "' + d + '".');
  return errors;
}
''', ret="[]"),
 ],
 app=[
  sec(0, "", '''
const KEY = "jspa-plan";
const $ = (id) => document.querySelector("#" + id);
let tasks = loadTasks();
const day = (iso) => new Date(iso + "T00:00:00Z").toLocaleDateString("en-GB", { day: "numeric", month: "short", timeZone: "UTC" });
const titleOf = (id) => tasks.find((t) => t.id === id).title;
'''),
  sec(1, "one li per task in topoSort order: '<title> · <days> days · <owner>' plus ' · after <dep titles>'; a topoSort error goes to #plan-error", '''
// The order of work.
function renderOrder() {
  try {
    $("order").replaceChildren(...topoSort(tasks).map((id) => {
      const t = tasks.find((x) => x.id === id);
      const after = t.deps.length ? " · after " + t.deps.map(titleOf).join(", ") : "";
      return Object.assign(document.createElement("li"), { textContent: t.title + " · " + t.days + " days · " + t.owner + after });
    }));
    return true;
  } catch (error) {
    $("plan-error").textContent = error.message;
    return false;
  }
}
'''),
  sec(2, "a row per scheduled task: done checkbox (data-done, aria-label), title, owner, '2 Mar – 3 Mar', slack ('0 days (critical)' or 'n days'), statusOf; #summary 'Critical path: … · 14 days · ends 15 Mar 2026'", '''
// The schedule table and the summary.
function renderSchedule() {
  const rows = schedule(tasks, START);
  const a = analyzeSchedule(tasks);
  $("schedule").replaceChildren(...rows.map((r) => {
    const t = tasks.find((x) => x.id === r.id);
    const tr = document.createElement("tr");
    tr.dataset.id = r.id;
    const box = Object.assign(document.createElement("input"), { type: "checkbox", checked: t.done });
    box.dataset.done = r.id;
    box.setAttribute("aria-label", "Done: " + t.title);
    const slack = a.slack[r.id] === 0 ? "0 days (critical)" : a.slack[r.id] + " days";
    const cells = [box, t.title, t.owner, day(r.startDate) + " – " + day(r.endDate), slack, statusOf(tasks, r.id)];
    for (const c of cells) {
      const td = document.createElement("td");
      td.append(c);
      tr.append(td);
    }
    return tr;
  }));
  const last = rows.reduce((m, r) => (r.end > m.end ? r : m), rows[0]);
  $("summary").textContent = "Critical path: " + a.critical.map(titleOf).join(" → ") + " · " + a.finish + " days · ends " + new Date(last.endDate + "T00:00:00Z").toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric", timeZone: "UTC" });
}
'''),
  sec(2, "a .gantt-row per task with a .gantt-bar at left = start/finish %, width = days/finish %; class crit for critical tasks, done for done ones; role=img with an aria-label like 'Build the site: day 7 to 11'", '''
// The timeline chart.
function renderGantt() {
  const a = analyzeSchedule(tasks);
  $("gantt").replaceChildren(...schedule(tasks, START).map((r) => {
    const row = Object.assign(document.createElement("div"), { className: "gantt-row" });
    const bar = Object.assign(document.createElement("div"), { className: "gantt-bar", textContent: r.title });
    if (a.critical.includes(r.id)) bar.classList.add("crit");
    if (tasks.find((t) => t.id === r.id).done) bar.classList.add("done");
    bar.style.left = (r.start / a.finish) * 100 + "%";
    bar.style.width = ((r.end - r.start) / a.finish) * 100 + "%";
    bar.setAttribute("role", "img");
    bar.setAttribute("aria-label", r.title + ": day " + (r.start + 1) + " to " + r.end);
    row.append(bar);
    return row;
  }));
}
'''),
  sec(3, "the progress bar (aria-valuenow, width) and '#progress-text' '1 of 6 tasks done · 12%'", '''
// Progress.
function renderProgress() {
  const p = progress(tasks);
  $("progress").setAttribute("aria-valuenow", String(p.percent));
  $("progress").querySelector("span").style.width = p.percent + "%";
  $("progress-text").textContent = p.done + " of " + p.total + " tasks done · " + p.percent + "%";
}
'''),
  sec(3, "checkbox change → toggleDone in try/catch; on error show it in #plan-error and undo the tick; on success clear the error, save and render", '''
// Completing and reopening tasks.
function bindToggle() {
  $("schedule").addEventListener("change", (event) => {
    const box = event.target.closest("[data-done]");
    if (!box) return;
    try {
      tasks = toggleDone(tasks, box.dataset.done);
      $("plan-error").textContent = "";
    } catch (error) {
      $("plan-error").textContent = error.message;
      box.checked = !box.checked;
      return;
    }
    save();
    render();
  });
}
'''),
  sec(3, "on submit validateNewTask with { title, owner, days: Number, deps }; show errors or add { id: slug of the title, …, done: false }, save, reset and render", '''
// The add-task form.
function bindForm() {
  $("task-form").addEventListener("submit", (event) => {
    event.preventDefault();
    const draft = {
      title: $("task-title").value.trim(),
      owner: $("task-owner").value.trim() || "Unassigned",
      days: Number($("task-days").value),
      deps: [...$("task-deps").querySelectorAll("input:checked")].map((i) => i.value),
    };
    const errors = validateNewTask(tasks, draft);
    $("form-errors").replaceChildren(...errors.map((e) => Object.assign(document.createElement("li"), { textContent: e })));
    if (errors.length) return;
    let id = draft.title.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "") || "task";
    while (tasks.some((t) => t.id === id)) id += "-2";
    tasks = [...tasks, { id, ...draft, done: false }];
    save();
    $("task-form").reset();
    render();
  });
}
'''),
  sec(3, "a legend plus one checkbox per task (value = id)", '''
// The 'Starts after' choices.
function renderDepChoices() {
  $("task-deps").replaceChildren(Object.assign(document.createElement("legend"), { textContent: "Starts after" }), ...tasks.map((t) => {
    const label = document.createElement("label");
    label.append(Object.assign(document.createElement("input"), { type: "checkbox", value: t.id }), " " + t.title);
    return label;
  }));
}
'''),
  sec(3, "save writes tasks to KEY", '''
// Saves the plan.
function save() {
  localStorage.setItem(KEY, JSON.stringify(tasks));
}
'''),
  sec(3, "parse KEY in try/catch; use it only when it is an array that topoSort accepts; otherwise a copy of PLAN", '''
// Loads the plan.
function loadTasks() {
  try {
    const saved = JSON.parse(localStorage.getItem(KEY));
    if (Array.isArray(saved) && saved.length) {
      topoSort(saved);
      return saved;
    }
  } catch (e) {
    // fall through to the starting plan
  }
  return structuredClone(PLAN);
}
''', ret="structuredClone(PLAN)"),
  sec(0, "", '''
function render() {
  if (!renderOrder()) return;
  renderSchedule();
  renderGantt();
  renderProgress();
  renderDepChoices();
}
bindToggle();
bindForm();
render();
'''),
 ],
 tests=[
  dict(stage=1, name="Dependency order", kind="value", expr="[topoSort(PLAN), topoSort([{ id: 'b', deps: ['a'] }, { id: 'a', deps: [] }])]", expect=[["brief", "design", "content", "build", "review", "launch"], ["a", "b"]]),
  dict(stage=1, name="Cycles and unknown tasks", kind="value", expr="(() => { const msg = (t) => { try { topoSort(t); return 'ok'; } catch (e) { return e.message; } }; const loop = [{ id: 'a', deps: ['c'] }, { id: 'b', deps: ['a'] }, { id: 'c', deps: ['b'] }]; return [findCycle(PLAN), findCycle(loop), msg(loop), msg([{ id: 'a', deps: ['a'] }]), msg([{ id: 'a', deps: ['zz'] }])]; })()", expect=[None, ["a", "c", "b", "a"], "Dependency cycle: a → c → b → a", "Dependency cycle: a → a", "Task \"a\" depends on unknown task \"zz\"."]),
  dict(stage=2, name="Schedule", kind="value", expr="schedule(PLAN, START).map((r) => r.id + ' ' + r.start + '-' + r.end + ' ' + r.startDate + '..' + r.endDate)", expect=["brief 0-2 2026-03-02..2026-03-03", "design 2-6 2026-03-04..2026-03-07", "content 2-5 2026-03-04..2026-03-06", "build 6-11 2026-03-08..2026-03-12", "review 11-13 2026-03-13..2026-03-14", "launch 13-14 2026-03-15..2026-03-15"]),
  dict(stage=2, name="Slack and the critical path", kind="value", expr="[analyzeSchedule(PLAN), analyzeSchedule(PLAN.map((t) => (t.id === 'content' ? { ...t, days: 10 } : t))).critical]", expect=[{"finish": 14, "slack": {"brief": 0, "design": 0, "content": 6, "build": 0, "review": 0, "launch": 0}, "critical": ["brief", "design", "build", "review", "launch"]}, ["brief", "content", "review", "launch"]]),
  dict(stage=3, name="Status and progress", kind="value", expr="(() => { const t = toggleDone(PLAN, 'brief'); return [PLAN.map((x) => statusOf(PLAN, x.id)), t.map((x) => statusOf(t, x.id)), progress(t), progress(PLAN), PLAN[0].done]; })()", expect=[["ready", "blocked", "blocked", "blocked", "blocked", "blocked"], ["done", "ready", "ready", "blocked", "blocked", "blocked"], {"done": 1, "total": 6, "percent": 12}, {"done": 0, "total": 6, "percent": 0}, False]),
  dict(stage=3, name="Order is enforced", kind="value", expr="(() => { const msg = (f) => { try { f(); return 'ok'; } catch (e) { return e.message; } }; const t = toggleDone(toggleDone(PLAN, 'brief'), 'design'); return [msg(() => toggleDone(PLAN, 'launch')), msg(() => toggleDone(t, 'brief')), toggleDone(t, 'design').find((x) => x.id === 'design').done]; })()", expect=["Finish Accessibility review first.", "Reopen Design the pages first.", False]),
  dict(stage=3, name="New task validation", kind="value", expr="[validateNewTask(PLAN, { title: '', days: 0, deps: ['nope'] }), validateNewTask(PLAN, { title: 'launch', days: 2.5, deps: [] }), validateNewTask(PLAN, { title: 'Announce', days: 1, deps: ['launch'] })]", expect=[["Give the task a title.", "Days must be a whole number from 1 to 60.", "Unknown dependency \"nope\"."], ["A task called \"launch\" already exists.", "Days must be a whole number from 1 to 60."], []]),
 ],
 ui=[
  dict(stage=1, name="Tasks in dependency order", kind="check", code="const items = [...document.querySelectorAll('#order li')].map((li) => li.textContent); return items.length === 6 && items[0] === 'Write the brief · 2 days · Ana' && items[4] === 'Accessibility review · 2 days · Lee · after Build the site, Write the content'", expectText="6 tasks, review after build and content"),
  dict(stage=2, name="Schedule, slack and the critical path", kind="check", code="const row = (id) => [...document.querySelector('#schedule tr[data-id=\"' + id + '\"]').cells].map((c) => c.textContent); return document.querySelector('#summary').textContent === 'Critical path: Write the brief → Design the pages → Build the site → Accessibility review → Launch · 14 days · ends 15 Mar 2026' && row('content')[3] === '4 Mar – 6 Mar' && row('content')[4] === '6 days' && row('build')[4] === '0 days (critical)'", expectText="the critical path summary and 6 days of slack"),
  dict(stage=2, name="The timeline", kind="check", code="const bars = [...document.querySelectorAll('#gantt .gantt-bar')]; const build = bars.find((b) => b.textContent === 'Build the site'); return bars.length === 6 && document.querySelectorAll('#gantt .crit').length === 5 && build.getAttribute('aria-label') === 'Build the site: day 7 to 11' && Math.round(parseFloat(build.style.left)) === 43", expectText="6 bars, 5 critical"),
  dict(stage=3, name="Tasks must be finished in order", kind="check", code="const box = (id) => document.querySelector('[data-done=\"' + id + '\"]'); const launch = box('launch'); launch.checked = true; launch.dispatchEvent(new Event('change', { bubbles: true })); const err = document.querySelector('#plan-error').textContent; const unticked = !box('launch').checked; const brief = box('brief'); brief.checked = true; brief.dispatchEvent(new Event('change', { bubbles: true })); const status = (id) => document.querySelector('#schedule tr[data-id=\"' + id + '\"]').cells[5].textContent; return err === 'Finish Accessibility review first.' && unticked && document.querySelector('#plan-error').textContent === '' && document.querySelector('#progress-text').textContent === '1 of 6 tasks done · 12%' && status('design') === 'ready' && status('build') === 'blocked'", expectText="'Finish Accessibility review first.', then 12%"),
  dict(stage=3, name="Adding a task", kind="check", code="document.querySelector('#task-form').requestSubmit(); const errors = [...document.querySelectorAll('#form-errors li')].map((li) => li.textContent).join('|'); document.querySelector('#task-title').value = 'Announce the launch'; document.querySelector('#task-days').value = '2'; document.querySelector('#task-deps input[value=launch]').checked = true; document.querySelector('#task-form').requestSubmit(); return errors === 'Give the task a title.|Days must be a whole number from 1 to 60.' && document.querySelectorAll('#order li').length === 7 && document.querySelector('#summary').textContent.endsWith('16 days · ends 17 Mar 2026') && JSON.parse(localStorage.getItem('jspa-plan')).length === 7", expectText="two messages, then 7 tasks and 16 days"),
 ],
 stages=[
  dict(n=1, slug="dependency-order", title="Dependency order", lessons=["lesson-130", "lesson-129"], goal="Put tasks in a valid order and explain plans that cannot be ordered.", concepts=["graphs as data", "depth-first search", "topological order"],
       steps=["Read PLAN: each task lists the tasks it depends on.", "Implement findCycle and topoSort.", "Implement renderOrder.", "Run the tests."]),
  dict(n=2, slug="schedule-and-critical-path", title="Schedule and critical path", lessons=["lesson-130", "lesson-128"], goal="Turn durations into dates and find the tasks that decide the end date.", concepts=["earliest start", "slack", "critical path", "date arithmetic in UTC"],
       steps=["Implement schedule and analyzeSchedule.", "Implement renderSchedule and renderGantt.", "Check the critical path and slack.", "Run the tests."]),
  dict(n=3, slug="track-and-extend", title="Track and extend", lessons=["lesson-127", "lesson-133"], goal="Track completion safely and add new tasks.", concepts=["status rules", "guarding invariants", "validation"],
       steps=["Implement statusOf, progress, toggleDone and validateNewTask.", "Implement renderProgress, bindToggle, bindForm, save and loadTasks.", "Complete tasks and add one.", "Run all the tests."]),
 ],
 troubleshooting=[("topoSort never finishes.", "Check for cycles before the loop; a cycle means no task can be placed."), ("Dates are a day off.", "Work in UTC: new Date(iso + 'T00:00:00Z') and getUTCDate/setUTCDate."), ("Everything shows as critical.", "Latest start must come from the tasks that depend on this one, not from its own dependencies.")],
 extensions=["Skip weekends when turning days into dates.", "Let tasks be edited, and reject edits that create a cycle with findCycle.", "Show each owner's workload per week."],
 prompts=prompts("Project Management Application", "explain how analyzeSchedule computes slack.", "check toggleDone for ways to finish tasks out of order.", "add weekend-aware dates without changing schedule's tests."),
 sampleData={"plan.json": PLAN},
 demo="const b = document.querySelector('[data-done=brief]'); b.checked = true; b.dispatchEvent(new Event('change', { bubbles: true }));",
)
