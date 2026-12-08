function legacyLabel(qty, unit) {                        // old code nobody wants to touch
  var q = qty || 1;
  if (unit == null) unit = "item";
  return q + " " + unit + (q == 1 ? "" : "s");
}
const inputs = [[3, "box"], [1, "box"], [0, "box"], [2, undefined], ["2", "cup"]];
const recorded = inputs.map((args) => legacyLabel(...args));
console.log(recorded);
const refactored = (qty = 1, unit = "item") => qty + " " + unit + (qty === 1 ? "" : "s");   // suggested
inputs.forEach((args, i) => {
  const now = refactored(...args);
  if (now !== recorded[i]) console.log("changed for", args, ":", JSON.stringify(recorded[i]), "->", JSON.stringify(now));
});
