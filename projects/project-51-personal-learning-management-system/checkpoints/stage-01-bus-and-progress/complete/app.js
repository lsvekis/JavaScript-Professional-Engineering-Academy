// app.js · renders course cards, the course page, the quiz, notifications and the certificate, and listens to the LMS's events. You write this file.

const KEY = "jspa-lms";
const $ = (id) => document.querySelector("#" + id);
const bus = createBus();
let openId = null;
// Adds a notification.
function notify(text) {
  $("notices").prepend(Object.assign(document.createElement("li"), { textContent: text }));
}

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

// Shows one course.
function openCourse(id) {
  // TODO (stage 2): show #detail for the course: title, next-up line, a lesson list with 'Mark complete' buttons (or '✓ Done'), and a quiz form with one fieldset of radio buttons per question
}

// Forwards clicks and submits to the service.
function bindEvents() {
  // TODO (stage 2): clicks on #courses enroll or open; clicks on #lessons complete a lesson; quiz submit collects the checked radios into { q1: 1, … } and calls lms.submitQuiz
}

// Subscribes the page to the service's events.
function subscribe() {
  // TODO (stage 2): bus handlers: enrolled → 'Enrolled in <title>'; lesson:completed → 'Completed <title> (<percent>%)'; quiz:graded → #quiz-result 'Quiz: c of t (p%). Passed.' or '… Not passed yet. Review q2, q3.'; every event re-renders the cards and the open course
}

// The summary line.
function renderOverview() {
  // TODO (stage 3): #overview gets overview(COURSES, lms.state)
}

// Certificates and saving, both driven by events.
function subscribeMore() {
  // TODO (stage 3): course:completed → notify 'Course completed: <title>', show #certificate with certificate(#learner value, course, today) and focus it; every event saves lms.state to localStorage
}

// Loads saved progress.
function loadState() {
  // TODO (stage 3): parse KEY in try/catch; valid when enrolled is an array and done and quiz are objects; otherwise emptyState()
  return emptyState();
}

const lms = createLms({ courses: COURSES, bus, state: loadState() });
subscribe();
subscribeMore();
bindEvents();
renderCourses();
renderOverview();
