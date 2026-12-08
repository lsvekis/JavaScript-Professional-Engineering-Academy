const adr = {
  id: "ADR-003",
  title: "Use SQLite for the first release",
  status: "accepted",
  context: "One server, under 50 concurrent users, team knows SQL, backups must be simple.",
  decision: "Store data in a single SQLite file with nightly copies to object storage.",
  alternatives: ["PostgreSQL (more operations work now)", "JSON files (no constraints or queries)"],
  consequences: ["Simple deployment", "Must migrate if we need several servers"]
};
const required = ["id", "title", "status", "context", "decision", "alternatives", "consequences"];
const missing = required.filter((k) => !adr[k] || (Array.isArray(adr[k]) && !adr[k].length));
console.log(adr.id + ": " + adr.title + " [" + adr.status + "]");
console.log("alternatives considered:", adr.alternatives.length, "| consequences:", adr.consequences.length);
console.log(missing.length ? "missing: " + missing : "complete");
