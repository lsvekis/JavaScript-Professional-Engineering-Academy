const merged = [
  "const TAX = 0.13;",
  "<<<<<<< ours",
  "const SHIPPING = 5;",
  "=======",
  "const SHIPPING = 7;",
  ">>>>>>> theirs",
  "const CURRENCY = 'CAD';"
];
const resolved = merged.filter((line) => line !== "const SHIPPING = 5;" && !/^(<<<<<<<|=======|>>>>>>>)/.test(line));
const hasMarkers = resolved.some((l) => /^(<<<<<<<|=======|>>>>>>>)/.test(l));
console.log(hasMarkers ? "still conflicted" : resolved.join(" "));
