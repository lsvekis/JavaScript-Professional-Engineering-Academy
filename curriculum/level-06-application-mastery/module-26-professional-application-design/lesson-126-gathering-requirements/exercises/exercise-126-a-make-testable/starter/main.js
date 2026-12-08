const requirement = { id: "R7", text: "The report page should load quickly", maxMs: null };
const measuredMs = [850, 920, 1100, 780, 990];
const passes = requirement.maxMs !== null && measuredMs.every((ms) => ms <= requirement.maxMs);
console.log(requirement.id, passes ? "met" : "cannot verify or not met");
