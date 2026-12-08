async function processInChunks(name, yieldToTasks) {
  const log = [];
  setTimeout(() => log.push("click handled"), 0); // a click arrives while we work
  for (let i = 0; i < 2; i++) {
    log.push("chunk " + i);
    if (yieldToTasks) await new Promise((r) => setTimeout(r, 0));
    else await Promise.resolve();
  }
  console.log(name + ":", log.join(" | "));
}
await processInChunks("microtask chunks", false);
await processInChunks("task chunks", true);
