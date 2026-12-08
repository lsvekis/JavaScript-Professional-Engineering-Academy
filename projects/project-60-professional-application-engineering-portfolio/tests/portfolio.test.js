// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/portfolio.js")));
const { ENTRIES, SKILLS, caseStudy, exportPortfolio, importPortfolio, portfolioSummary, readiness, skillsMatrix, sortEntries, toMarkdown, validateEntry } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Validating entries", () => {
  same([validateEntry({ title: '', project: 0, summary: 'short', skills: [], repo: 'http://x', tests: -1 }, ENTRIES), validateEntry({ ...ENTRIES[0], id: 'new', skills: ['DOM', 'Magic'] }, ENTRIES), validateEntry(ENTRIES[0], ENTRIES)], [["Give the entry a title.", "Project must be a number from 1 to 60.", "Summary must be 40–280 characters.", "Choose at least one skill.", "Code link must start with https://.", "Tests must be a whole number of 0 or more."], ["An entry for project 23 already exists.", "Unknown skill \"Magic\"."], []]);
});
test("Stage 1: Readiness", () => {
  same([ENTRIES.map((e) => readiness(e).score), readiness(ENTRIES[1]).missing, readiness({ summary: '', skills: [], tests: 0 })], [[100, 80, 80, 80, 100], ["Add at least 10 tests."], {"score": 0, "missing": ["Write a longer summary.", "Add a code link.", "Add at least 10 tests.", "Run an accessibility check.", "Show at least two skills."]}]);
});
test("Stage 2: Skills matrix", () => {
  same(skillsMatrix(ENTRIES).map((r) => r.skill + ':' + r.projects.join('/')), ["DOM:23/31", "Async:31", "Testing:50/54/59", "Node.js:50", "Architecture:50/54/59", "Accessibility:23", "AI:59", "Security:50", "Performance:"]);
});
test("Stage 2: Sorting and the summary", () => {
  same([sortEntries(ENTRIES, 'readiness').map((e) => e.id), sortEntries(ENTRIES, 'level').map((e) => e.id), sortEntries(ENTRIES, 'title').map((e) => e.id), ENTRIES[0].id, portfolioSummary(ENTRIES), portfolioSummary([])], [["e5", "e1", "e4", "e3", "e2"], ["e4", "e5", "e3", "e2", "e1"], ["e5", "e4", "e1", "e3", "e2"], "e1", {"entries": 5, "ready": 2, "average": 88, "levels": [3, 4, 5, 6], "gaps": ["Performance"]}, {"entries": 0, "ready": 0, "average": 0, "levels": [], "gaps": ["DOM", "Async", "Testing", "Node.js", "Architecture", "Accessibility", "AI", "Security", "Performance"]}]);
});
test("Stage 3: Markdown and case studies", () => {
  same([toMarkdown([ENTRIES[3]]), caseStudy(ENTRIES[2])], ["# Portfolio\n\n## Code Review Dashboard\nProject 54 · Level 6 · Architecture, Testing\n\nParses a diff, runs review rules, scores risk and writes the review decision as Markdown.\n\n- Tests: 22\n- Accessibility checked: yes", "## Professional REST API and Client: case study\n\n**Challenge:** Checking permissions in one place for every route.\n\n**What I built:** A project tracker API with roles, validation and tests, plus a browser client for it.\n\n**What I learned:** Middleware keeps cross-cutting rules out of handlers.\n\n**Evidence:** 40 tests, accessibility not yet checked, code at https://github.com/example/project-tracker"]);
});
test("Stage 3: Import and export", () => {
  same((() => { const back = importPortfolio(exportPortfolio(ENTRIES)); const dup = importPortfolio(JSON.stringify({ version: 1, entries: [ENTRIES[0], { ...ENTRIES[0], id: 'x' }] })); return [back.entries.length, back.errors, dup.entries.length, dup.errors, importPortfolio('{').errors, importPortfolio('[]').errors]; })(), [5, [], 1, ["Entry 2 (Expense Tracking Dashboard): An entry for project 23 already exists."], ["The file is not valid JSON."], ["Not a portfolio file."]]);
});
