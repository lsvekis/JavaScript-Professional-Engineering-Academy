function brief(plan) {
  for (const k of ["name", "user", "problem"]) if (!plan[k]) throw new Error(k + " is required");
  const mvp = plan.features.filter((f) => f.mvp), later = plan.features.filter((f) => !f.mvp);
  if (!mvp.length) throw new Error("no MVP features");
  const days = mvp.reduce((s, f) => s + f.days, 0);
  const lines = [plan.name + ": for " + plan.user, "Problem: " + plan.problem, "MVP: " + mvp.map((f) => f.name).join(", ") + " (" + days + " days)"];
  if (later.length) lines.push("Later: " + later.map((f) => f.name).join(", "));
  lines.push("Skills: " + plan.skills.join(", "));
  if (days > plan.weeks * 5) lines.push("Risk: MVP needs " + days + " days but only " + plan.weeks * 5 + " are available");
  if (plan.skills.length < 5) lines.push("Risk: fewer than 5 skills shown");
  return lines;
}
const plan = { name: "ShiftMate", user: "volunteer coordinators", problem: "shift rotas live in group chats and get lost",
  features: [{ name: "rota view", days: 4, mvp: true }, { name: "sign up", days: 5, mvp: true }, { name: "swap shifts", days: 6, mvp: true }, { name: "SMS reminders", days: 4, mvp: false }],
  weeks: 3, skills: ["ui", "state", "storage", "testing"] };
console.log(brief(plan).join("\n"));
try { brief({ ...plan, features: [{ name: "x", days: 1, mvp: false }] }); } catch (e) { console.log(e.message); }
