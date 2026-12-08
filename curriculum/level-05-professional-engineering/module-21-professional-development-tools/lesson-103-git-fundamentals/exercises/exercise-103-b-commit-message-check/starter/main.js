// checkMessage(msg) returns an array of problems (empty when fine):
//  - "subject too long" when the first line is over 50 characters
//  - "use the imperative mood" when the subject starts with "Added", "Fixed" or "Updated"
//  - "missing blank line" when there is a second line that is not empty
//  - "ends with a period" when the subject ends with "."
const msgs = ["Fix cart rounding", "Fixed the bug.", "Add product search to the catalogue page with filters and paging", "Add tests\nCovers empty carts"];
for (const m of msgs) console.log(JSON.stringify(m.split("\n")[0]) + ": " + (checkMessage(m).join(", ") || "ok"));
