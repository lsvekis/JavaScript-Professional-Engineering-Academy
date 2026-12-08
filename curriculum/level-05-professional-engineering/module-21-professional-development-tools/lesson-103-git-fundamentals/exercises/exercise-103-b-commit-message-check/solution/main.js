function checkMessage(msg) {
  const [subject, second] = msg.split("\n");
  const problems = [];
  if (subject.length > 50) problems.push("subject too long");
  if (/^(Added|Fixed|Updated)\b/.test(subject)) problems.push("use the imperative mood");
  if (second !== undefined && second !== "") problems.push("missing blank line");
  if (subject.endsWith(".")) problems.push("ends with a period");
  return problems;
}
const msgs = ["Fix cart rounding", "Fixed the bug.", "Add product search to the catalogue page with filters and paging", "Add tests\nCovers empty carts"];
for (const m of msgs) console.log(JSON.stringify(m.split("\n")[0]) + ": " + (checkMessage(m).join(", ") || "ok"));
