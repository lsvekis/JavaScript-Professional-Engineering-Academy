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

// The summary line.
function renderOverview() {
  $("overview").textContent = overview(COURSES, lms.state);
}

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

// Loads saved progress.
function loadState() {
  try {
    const s = JSON.parse(localStorage.getItem(KEY));
    return s && Array.isArray(s.enrolled) && s.done && typeof s.done === "object" && s.quiz && typeof s.quiz === "object" ? s : emptyState();
  } catch (e) {
    return emptyState();
  }
}

const lms = createLms({ courses: COURSES, bus, state: loadState() });
subscribe();
subscribeMore();
bindEvents();
renderCourses();
renderOverview();
