function mergeKind(mainHistory, branchHistory) {
  const base = mainHistory[0];
  if (branchHistory.includes(base)) return "fast-forward: main moves to " + branchHistory[0];
  const common = mainHistory.find((c) => branchHistory.includes(c));
  return "merge commit with parents " + mainHistory[0] + " and " + branchHistory[0] + " (common ancestor " + common + ")";
}
console.log(mergeKind(["c2", "c1"], ["c4", "c3", "c2", "c1"]));
console.log(mergeKind(["c5", "c2", "c1"], ["c4", "c3", "c2", "c1"]));
