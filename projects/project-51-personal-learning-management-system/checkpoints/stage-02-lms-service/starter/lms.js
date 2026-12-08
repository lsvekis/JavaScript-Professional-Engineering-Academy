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
  // TODO (stage 2): count answers[q.id] === q.answer; percent rounded; passed when percent >= PASS_MARK; wrong = ids of the others
  return { correct: 0, total: quiz.length, percent: 0, passed: false, wrong: [] };
}

// Is the course finished?
function isComplete(course, state) {
  // TODO (stage 2): every lesson done and the best quiz score >= PASS_MARK
  return false;
}

// The LMS service: owns the state and announces every change on the bus.
function createLms({ courses, bus, state = emptyState() }) {
  // TODO (stage 2): keep the state in a closure; enroll, complete and submitQuiz update it and emit 'enrolled', 'lesson:completed' { courseId, lessonId, title, percent }, 'quiz:graded' { courseId, ...grade }; emit 'course:completed' once when an action finishes the course
  return { state, enroll: () => false, complete: () => false, submitQuiz: () => null };
}

// The next lesson to take.
function nextLesson(course, state) {
  // TODO (stage 3): the first lesson not in state.done, or null
  return null;
}

// Certificate text. dateIso: "2026-03-10".
function certificate(name, course, dateIso) {
  // TODO (stage 3): 'Certificate of completion: <name> completed <title> on 10 March 2026.' with the date in en-GB long form (UTC)
  return "";
}

// One line about all courses.
function overview(courses, state) {
  // TODO (stage 3): 'n enrolled · n completed · n min left' over the enrolled courses
  return "";
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { COURSES, PASS_MARK, emptyState, createBus, completeLesson, courseProgress, gradeQuiz, isComplete, createLms, nextLesson, certificate, overview };
}
