// Generated: capitalise the first letter of each word.
const titleCase = (s) => s.split(" ").map((w) => w[0].toUpperCase() + w.slice(1)).join(" ");
// Write check(fn, cases): for each [input, expected] print "✓ <json input>" when fn(input) === expected,
// "✗ <json input> -> <json actual>" when different, and "✗ <json input> threw <error name>" when fn throws.
const cases = [["hello world", "Hello World"], ["", ""], ["a  b", "A  B"], ["élan vital", "Élan Vital"]];
check(titleCase, cases);
