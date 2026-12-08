// runCli(args, fs) resolves to { code, out } where out is an array of lines. Tasks live in tasks.json (an array).
//   add <text...>  -> "Added 3: Call Sam"        (number = position in the list)
//   list           -> "1. [ ] Buy milk" lines, or "No tasks" when empty
//   done <n>       -> "Done: Buy milk"; invalid n -> code 1, out ["No task <n>"]
//   anything else  -> code 1, out ["Usage: tasks add|list|done"]
// A missing tasks.json means an empty list.
const fs = academy.fs({ "tasks.json": JSON.stringify([{ text: "Buy milk", done: false }, { text: "Pay rent", done: false }]) });
(async () => {
  for (const args of [["add", "Call", "Sam"], ["done", "1"], ["list"], ["done", "9"]]) {
    const r = await runCli(args, fs);
    console.log(r.code, r.out.join(" | "));
  }
})().catch((e) => console.log(e.message));
