// createPromptLibrary() returns:
//   add(name, template): stores a template; throws Error("Template <name> exists") for duplicates
//   render(name, values): fills every {key}; throws Error("Unknown template <name>") or
//     Error("Missing values: <keys joined with ', '>") listing each missing key once, in order of appearance
//   rate(name, accepted): records a boolean outcome for that template
//   stats(): array of { name, uses, acceptance } sorted by name, where uses counts rate() calls
//     and acceptance is a whole-number percentage string ("-" when there are no uses)
const lib = createPromptLibrary();
lib.add("tests", "Write {count} unit tests for {fn} covering {edge}.");
lib.add("explain", "Explain this error for a {level} developer: {error}");
console.log(lib.render("tests", { count: 5, fn: "slugify", edge: "empty strings" }));
try { lib.render("explain", {}); } catch (e) { console.log(e.message); }
lib.rate("tests", true); lib.rate("tests", true); lib.rate("tests", false);
console.log(lib.stats());
