const steps = [["lint", () => true], ["test", () => false], ["deploy", () => true]];
let stopped = false;
for (const [name, run] of steps) {
  const ok = run();
  console.log(name + (ok ? " ok" : " FAILED"));
  if (!ok) { stopped = true; break; }
}
if (stopped) console.log("stopped before deploy");
