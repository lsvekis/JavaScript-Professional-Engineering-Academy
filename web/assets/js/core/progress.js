// Progress and mastery. Mastery is based on demonstrated work (passed tests, solved investigations,
// correct answers), never on page views alone.
import * as store from "../storage/store.js";

export const STATES = ["not-started", "explored", "practiced", "demonstrated", "mastered"];
export const STATE_LABEL = { "not-started": "Not started", explored: "Explored", practiced: "Practiced", demonstrated: "Demonstrated", mastered: "Mastered" };
const listeners = new Set();
export function onChange(fn) { listeners.add(fn); return () => listeners.delete(fn); }
const emit = () => listeners.forEach((f) => { try { f(); } catch (e) {} });

export async function record(key, patch) {
  const cur = (await store.get(key)) || {};
  const next = Object.assign({}, cur, typeof patch === "function" ? patch(cur) : patch, { updated: Date.now() });
  await store.set(key, next); emit(); return next;
}
export const read = (key) => store.get(key);

export async function lessonState(lesson) {
  // lesson: { id, exercises:[ids], quiz:[ids], debug: id, examples:[ids] }
  const d = await store.all();
  return computeLessonState(lesson, d);
}
export function computeLessonState(lesson, d) {
  const g = (k) => d[k] || {};
  const visited = !!g("lesson:" + lesson.id).visited;
  const ran = (lesson.examples || []).some((id) => g("example:" + id).runs > 0);
  const passed = (lesson.exercises || []).filter((id) => g("exercise:" + id).passed).length;
  const pred = !!g("prediction:" + lesson.id).answered;
  const quizIds = lesson.quiz || [];
  const quizCorrect = quizIds.filter((q) => g("quiz:" + q).correct).length;
  const quizPct = quizIds.length ? quizCorrect / quizIds.length : 0;
  const debugSolved = lesson.debug ? !!g("debug:" + lesson.debug).solved : true;
  const total = (lesson.exercises || []).length;
  let state = "not-started";
  if (visited || ran) state = "explored";
  if (passed >= 1 || pred) state = "practiced";
  if (total && passed === total && quizPct >= 0.7) state = "demonstrated";
  if (state === "demonstrated" && debugSolved && quizPct >= 0.9) state = "mastered";
  return { state, passed, total, quizCorrect, quizTotal: quizIds.length, debugSolved, visited, ran, pred };
}

export function skillStates(lessons, skills, d) {
  // skills: { skillId: { title, lessons:[ids] } } → aggregated state per skill
  const out = {};
  for (const [sid, s] of Object.entries(skills)) {
    const states = s.lessons.map((lid) => { const L = lessons.find((x) => x.id === lid); return L ? computeLessonState(L, d).state : "not-started"; });
    const idx = states.map((x) => STATES.indexOf(x));
    const min = Math.min(...idx), max = Math.max(...idx);
    // a skill is only as strong as its weakest lesson, but shows "explored" as soon as any work exists
    out[sid] = { title: s.title, state: STATES[min > 0 ? min : (max > 0 ? 1 : 0)], lessons: s.lessons };
  }
  return out;
}

export async function getPrefs() { return Object.assign({ mode: "guided", theme: "auto", explain: "beginner" }, (await store.get("prefs")) || {}); }
export async function setPrefs(p) { const cur = await getPrefs(); const next = Object.assign(cur, p); await store.set("prefs", next); emit(); return next; }
export { store };
