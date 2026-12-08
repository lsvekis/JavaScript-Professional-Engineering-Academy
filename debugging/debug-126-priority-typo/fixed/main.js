const reqs = [{ id: "R1", priority: "must" }, { id: "R2", priority: "could" }, { id: "R3", priority: "Must " }, { id: "R4", priority: "must" }];
const plan = reqs.filter((r) => r.priority.trim().toLowerCase() === "must").map((r) => r.id);
console.log("release plan: " + plan.join(", "));
