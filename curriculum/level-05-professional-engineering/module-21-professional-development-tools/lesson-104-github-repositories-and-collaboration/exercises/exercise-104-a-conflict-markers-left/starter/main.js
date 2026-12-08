const merged = [
  "const TAX = 0.13;",
  "<<<<<<< ours",
  "const SHIPPING = 5;",
  "=======",
  "const SHIPPING = 7;",
  ">>>>>>> theirs",
  "const CURRENCY = 'CAD';"
];
// The team agreed on SHIPPING = 7. Resolve the conflict in `resolved`.
const resolved = merged.filter((line) => line !== "const SHIPPING = 5;");
const hasMarkers = resolved.some((l) => /^(<<<<<<<|=======|>>>>>>>)/.test(l));
console.log(hasMarkers ? "still conflicted" : resolved.join(" "));
