const tasks = [{ text: "Buy milk", done: false }, { text: "Pay rent", done: true }];
const commands = {
  list: (args) => tasks.filter((t) => args.includes("--done") || !t.done).map((t, i) => `${i + 1}. [${t.done ? "x" : " "}] ${t.text}`),
  add: (args) => { tasks.push({ text: args.join(" "), done: false }); return ["Added task " + tasks.length]; },
  count: () => [tasks.length + " tasks"]
};
function run(argv) {
  const [name, ...args] = argv;
  const handler = commands[name];
  if (!handler) return { code: 1, err: [`Unknown command "${name}". Try: ${Object.keys(commands).join(", ")}`] };
  return { code: 0, out: handler(args) };
}
console.log(run(["list"]).out.join("\n"));
console.log(run(["add", "Call", "Sam"]).out[0]);
console.log(run(["list", "--done"]).out.join("\n"));
console.log(run(["remove"]));
