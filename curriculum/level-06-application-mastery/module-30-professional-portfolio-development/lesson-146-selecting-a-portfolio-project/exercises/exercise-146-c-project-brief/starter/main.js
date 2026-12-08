// brief(plan) where plan = { name, user, problem, features: [{ name, days, mvp }], weeks, skills: [] }
// Validation (throw Error with the first problem): "name is required", "user is required", "problem is required",
//   "no MVP features".
// Returns lines:
//   "<name>: for <user>"
//   "Problem: <problem>"
//   "MVP: <mvp feature names joined ', '> (<mvp days> days)"
//   "Later: <non-mvp names joined ', '>"   (only when there are any)
//   "Skills: <skills joined ', '>"
//   "Risk: MVP needs <days> days but only <weeks * 5> are available"  (only when mvp days > weeks * 5)
//   "Risk: fewer than 5 skills shown"  (only when skills.length < 5)
const plan = { name: "ShiftMate", user: "volunteer coordinators", problem: "shift rotas live in group chats and get lost",
  features: [{ name: "rota view", days: 4, mvp: true }, { name: "sign up", days: 5, mvp: true }, { name: "swap shifts", days: 6, mvp: true }, { name: "SMS reminders", days: 4, mvp: false }],
  weeks: 3, skills: ["ui", "state", "storage", "testing"] };
console.log(brief(plan).join("\n"));
try { brief({ ...plan, features: [{ name: "x", days: 1, mvp: false }] }); } catch (e) { console.log(e.message); }
