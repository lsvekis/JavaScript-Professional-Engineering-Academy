// lms.js · a learning management service: an event bus, progress rules, quiz grading and an LMS service that announces every change as an event.

// Fictional courses.
const COURSES = [
  {
    "id": "js-basics",
    "title": "JavaScript Basics",
    "lessons": [
      {
        "id": "vars",
        "title": "Variables",
        "minutes": 10
      },
      {
        "id": "funcs",
        "title": "Functions",
        "minutes": 15
      },
      {
        "id": "arrays",
        "title": "Arrays",
        "minutes": 20
      }
    ],
    "quiz": [
      {
        "id": "q1",
        "text": "Which keyword declares a constant?",
        "options": [
          "let",
          "const",
          "var"
        ],
        "answer": 1
      },
      {
        "id": "q2",
        "text": "What does [1, 2, 3].length return?",
        "options": [
          "2",
          "3",
          "4"
        ],
        "answer": 1
      },
      {
        "id": "q3",
        "text": "Which method adds to the end of an array?",
        "options": [
          "push",
          "shift",
          "pop"
        ],
        "answer": 0
      }
    ]
  },
  {
    "id": "web-a11y",
    "title": "Accessible Interfaces",
    "lessons": [
      {
        "id": "labels",
        "title": "Labels and names",
        "minutes": 12
      },
      {
        "id": "focus",
        "title": "Focus order",
        "minutes": 18
      }
    ],
    "quiz": [
      {
        "id": "q1",
        "text": "Which attribute names a control that has no visible text?",
        "options": [
          "aria-label",
          "title",
          "alt"
        ],
        "answer": 0
      },
      {
        "id": "q2",
        "text": "Which key moves focus forward?",
        "options": [
          "Enter",
          "Tab",
          "Escape"
        ],
        "answer": 1
      }
    ]
  }
];
const PASS_MARK = 70;
const emptyState = () => ({ enrolled: [], done: {}, quiz: {} });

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

// Marks a lesson done (pure).
function completeLesson(state, courseId, lessonId) {
  if (!state.enrolled.includes(courseId)) throw new Error("Enroll in the course first.");
  const done = state.done[courseId] || [];
  if (done.includes(lessonId)) return state;
  return { ...state, done: { ...state.done, [courseId]: [...done, lessonId] } };
}

// Progress through one course.
function courseProgress(course, state) {
  const done = state.done[course.id] || [];
  const finished = course.lessons.filter((l) => done.includes(l.id));
  const minutesLeft = course.lessons.filter((l) => !done.includes(l.id)).reduce((s, l) => s + l.minutes, 0);
  return { done: finished.length, total: course.lessons.length, percent: Math.round((finished.length / course.lessons.length) * 100), minutesLeft };
}

// Grades a quiz. answers: { questionId: chosen option index }.
function gradeQuiz(quiz, answers) {
  const wrong = quiz.filter((q) => answers[q.id] !== q.answer).map((q) => q.id);
  const correct = quiz.length - wrong.length;
  const percent = Math.round((correct / quiz.length) * 100);
  return { correct, total: quiz.length, percent, passed: percent >= PASS_MARK, wrong };
}

// Is the course finished?
function isComplete(course, state) {
  return courseProgress(course, state).done === course.lessons.length && (state.quiz[course.id] || 0) >= PASS_MARK;
}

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

// The next lesson to take.
function nextLesson(course, state) {
  const done = state.done[course.id] || [];
  return course.lessons.find((l) => !done.includes(l.id)) || null;
}

// Certificate text. dateIso: "2026-03-10".
function certificate(name, course, dateIso) {
  const when = new Date(dateIso + "T00:00:00Z").toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });
  return "Certificate of completion: " + name + " completed " + course.title + " on " + when + ".";
}

// One line about all courses.
function overview(courses, state) {
  const mine = courses.filter((c) => state.enrolled.includes(c.id));
  const left = mine.reduce((s, c) => s + courseProgress(c, state).minutesLeft, 0);
  return mine.length + " enrolled · " + mine.filter((c) => isComplete(c, state)).length + " completed · " + left + " min left";
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { COURSES, PASS_MARK, emptyState, createBus, completeLesson, courseProgress, gradeQuiz, isComplete, createLms, nextLesson, certificate, overview };
}
