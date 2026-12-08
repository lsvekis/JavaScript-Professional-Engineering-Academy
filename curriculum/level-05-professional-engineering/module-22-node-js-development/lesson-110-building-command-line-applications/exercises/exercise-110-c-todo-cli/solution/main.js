async function load(fs) {
  try { return JSON.parse(await fs.readFile("tasks.json", "utf8")); }
  catch (e) { if (e.code === "ENOENT") return []; throw e; }
}
async function runCli(args, fs) {
  const [cmd, ...rest] = args;
  const tasks = await load(fs);
  const save = () => fs.writeFile("tasks.json", JSON.stringify(tasks));
  if (cmd === "add" && rest.length) {
    tasks.push({ text: rest.join(" "), done: false }); await save();
    return { code: 0, out: ["Added " + tasks.length + ": " + rest.join(" ")] };
  }
  if (cmd === "list") return { code: 0, out: tasks.length ? tasks.map((t, i) => `${i + 1}. [${t.done ? "x" : " "}] ${t.text}`) : ["No tasks"] };
  if (cmd === "done") {
    const n = Number(rest[0]);
    if (!Number.isInteger(n) || n < 1 || n > tasks.length) return { code: 1, out: ["No task " + rest[0]] };
    tasks[n - 1].done = true; await save();
    return { code: 0, out: ["Done: " + tasks[n - 1].text] };
  }
  return { code: 1, out: ["Usage: tasks add|list|done"] };
}
const fs = academy.fs({ "tasks.json": JSON.stringify([{ text: "Buy milk", done: false }, { text: "Pay rent", done: false }]) });
(async () => {
  for (const args of [["add", "Call", "Sam"], ["done", "1"], ["list"], ["done", "9"]]) {
    const r = await runCli(args, fs);
    console.log(r.code, r.out.join(" | "));
  }
})();
