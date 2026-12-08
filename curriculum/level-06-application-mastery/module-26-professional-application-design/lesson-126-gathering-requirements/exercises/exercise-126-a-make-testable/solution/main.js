const requirement = { id: "R7", text: "The report page loads within 1200 ms", maxMs: 1200 };
const measuredMs = [850, 920, 1100, 780, 990];
const passes = requirement.maxMs !== null && measuredMs.every((ms) => ms <= requirement.maxMs);
console.log(requirement.id, passes ? "met" : "cannot verify or not met");
