// createAiLog() returns { record(entry), report() }.
//   record({ task, accepted, testsPassed }) stores the entry; it throws Error("task is required") when task is empty
//   report() returns { total, accepted, acceptedUntested, acceptanceRate } where
//     acceptedUntested counts accepted entries whose testsPassed is not true,
//     acceptanceRate is accepted / total as a whole-number percentage string like "67%" ("0%" when empty).
const log = createAiLog();
log.record({ task: "regex for postcodes", accepted: true, testsPassed: true });
log.record({ task: "SQL migration", accepted: true });
log.record({ task: "rename variables", accepted: false });
console.log(log.report());
try { log.record({ task: "" }); } catch (e) { console.log(e.message); }
