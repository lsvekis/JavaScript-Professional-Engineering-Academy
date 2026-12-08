const cli = {
  name: "tasks", summary: "Manage a simple task list.",
  commands: { add: "Add a task: tasks add <text>", list: "List tasks (--done to include finished)", done: "Mark a task finished: tasks done <number>" }
};
function help(cli) {
  const width = Math.max(...Object.keys(cli.commands).map((c) => c.length));
  return [cli.name + " - " + cli.summary, "", "Commands:", ...Object.entries(cli.commands).map(([c, d]) => "  " + c.padEnd(width) + "  " + d), "", "Example: " + cli.name + " add \"Buy milk\""].join("\n");
}
console.log(help(cli));
