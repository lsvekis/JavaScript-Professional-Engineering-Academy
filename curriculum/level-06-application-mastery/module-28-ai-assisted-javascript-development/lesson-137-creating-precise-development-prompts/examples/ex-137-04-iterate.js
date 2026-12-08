const draft = (s) => s.toLowerCase().replace(/ /g, "-");     // first answer from an assistant
const cases = [["Hello World", "hello-world"], ["  Trim me  ", "trim-me"], ["C'est la vie!", "cest-la-vie"]];
const failures = cases.filter(([input, want]) => draft(input) !== want)
  .map(([input, want]) => JSON.stringify(input) + " gave " + JSON.stringify(draft(input)) + ", expected " + JSON.stringify(want));
console.log("Follow-up prompt:");
console.log("Your slugify fails these cases:\n- " + failures.join("\n- ") + "\nFix only these; keep the passing behaviour.");
