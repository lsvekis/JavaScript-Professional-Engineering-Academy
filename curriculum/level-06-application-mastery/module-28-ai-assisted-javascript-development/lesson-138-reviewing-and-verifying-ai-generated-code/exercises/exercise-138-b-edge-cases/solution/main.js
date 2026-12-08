const titleCase = (s) => s.split(" ").map((w) => w[0].toUpperCase() + w.slice(1)).join(" ");
function check(fn, cases) {
  for (const [input, expected] of cases) {
    try {
      const actual = fn(input);
      console.log(actual === expected ? "✓ " + JSON.stringify(input) : "✗ " + JSON.stringify(input) + " -> " + JSON.stringify(actual));
    } catch (e) {
      console.log("✗ " + JSON.stringify(input) + " threw " + e.name);
    }
  }
}
const cases = [["hello world", "Hello World"], ["", ""], ["a  b", "A  B"], ["élan vital", "Élan Vital"]];
check(titleCase, cases);
