function createAiLog() {
  const entries = [];
  return {
    record(entry) {
      if (!entry || !entry.task) throw new Error("task is required");
      entries.push({ ...entry });
    },
    report() {
      const total = entries.length;
      const acceptedList = entries.filter((e) => e.accepted);
      const accepted = acceptedList.length;
      const acceptedUntested = acceptedList.filter((e) => e.testsPassed !== true).length;
      const acceptanceRate = (total ? Math.round((accepted / total) * 100) : 0) + "%";
      return { total, accepted, acceptedUntested, acceptanceRate };
    }
  };
}
const log = createAiLog();
log.record({ task: "regex for postcodes", accepted: true, testsPassed: true });
log.record({ task: "SQL migration", accepted: true });
log.record({ task: "rename variables", accepted: false });
console.log(log.report());
try { log.record({ task: "" }); } catch (e) { console.log(e.message); }
