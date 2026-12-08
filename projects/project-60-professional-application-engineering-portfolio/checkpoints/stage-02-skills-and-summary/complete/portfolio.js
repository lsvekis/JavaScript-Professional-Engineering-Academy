// portfolio.js · the portfolio's rules: entry validation, a readiness score with the missing evidence, a skills matrix with gaps, sorting, summaries, Markdown and case-study writing, and JSON import/export.

// The skills a portfolio can show, and a fictional graduate's entries.
const SKILLS = ["DOM", "Async", "Testing", "Node.js", "Architecture", "Accessibility", "AI", "Security", "Performance"];
const ENTRIES = [
  {
    "id": "e1",
    "title": "Expense Tracking Dashboard",
    "project": 23,
    "level": 3,
    "skills": [
      "DOM",
      "Accessibility"
    ],
    "summary": "A dashboard that records expenses, filters them by month and category and draws an accessible chart.",
    "challenge": "Keeping the chart, the totals and the filters in sync.",
    "learned": "Render everything from one state object.",
    "repo": "https://github.com/example/expense-dashboard",
    "tests": 24,
    "a11yChecked": true
  },
  {
    "id": "e2",
    "title": "Weather Data Dashboard",
    "project": 31,
    "level": 4,
    "skills": [
      "Async",
      "DOM"
    ],
    "summary": "Loads several cities in parallel, survives a failing city and remembers the user's list.",
    "challenge": "One failed request hid every other city.",
    "learned": "Promise.allSettled keeps partial results.",
    "repo": "https://github.com/example/weather-dashboard",
    "tests": 8,
    "a11yChecked": true
  },
  {
    "id": "e3",
    "title": "Professional REST API and Client",
    "project": 50,
    "level": 5,
    "skills": [
      "Node.js",
      "Testing",
      "Security",
      "Architecture"
    ],
    "summary": "A project tracker API with roles, validation and tests, plus a browser client for it.",
    "challenge": "Checking permissions in one place for every route.",
    "learned": "Middleware keeps cross-cutting rules out of handlers.",
    "repo": "https://github.com/example/project-tracker",
    "tests": 40,
    "a11yChecked": false
  },
  {
    "id": "e4",
    "title": "Code Review Dashboard",
    "project": 54,
    "level": 6,
    "skills": [
      "Architecture",
      "Testing"
    ],
    "summary": "Parses a diff, runs review rules, scores risk and writes the review decision as Markdown.",
    "challenge": "Getting the new line numbers right in every hunk.",
    "learned": "Small parsers are easiest to test line by line.",
    "repo": "",
    "tests": 22,
    "a11yChecked": true
  },
  {
    "id": "e5",
    "title": "AI Knowledge Base",
    "project": 59,
    "level": 6,
    "skills": [
      "AI",
      "Architecture",
      "Testing"
    ],
    "summary": "Linked notes with TF-IDF search and AI answers that cite their sources and are checked.",
    "challenge": "Trusting AI answers without reading every note.",
    "learned": "Retrieval and verification matter more than the model.",
    "repo": "https://github.com/example/knowledge-base",
    "tests": 26,
    "a11yChecked": true
  }
];

// Checks an entry. existing = the other entries.
function validateEntry(entry, existing) {
  const errors = [];
  if (!String(entry.title || "").trim()) errors.push("Give the entry a title.");
  if (!Number.isInteger(entry.project) || entry.project < 1 || entry.project > 60) errors.push("Project must be a number from 1 to 60.");
  else if (existing.some((e) => e.project === entry.project && e.id !== entry.id)) errors.push("An entry for project " + entry.project + " already exists.");
  const summary = String(entry.summary || "").trim();
  if (summary.length < 40 || summary.length > 280) errors.push("Summary must be 40–280 characters.");
  const skills = Array.isArray(entry.skills) ? entry.skills : [];
  if (!skills.length) errors.push("Choose at least one skill.");
  for (const s of skills) if (!SKILLS.includes(s)) errors.push('Unknown skill "' + s + '".');
  if (entry.repo && !/^https:\/\/\S+$/.test(entry.repo)) errors.push("Code link must start with https://.");
  if (!Number.isInteger(entry.tests) || entry.tests < 0) errors.push("Tests must be a whole number of 0 or more.");
  return errors;
}

// How ready is an entry to share?
function readiness(entry) {
  const checks = [
    [String(entry.summary || "").trim().length >= 40, "Write a longer summary."],
    [Boolean(entry.repo), "Add a code link."],
    [entry.tests >= 10, "Add at least 10 tests."],
    [entry.a11yChecked === true, "Run an accessibility check."],
    [(entry.skills || []).length >= 2, "Show at least two skills."],
  ];
  return { score: checks.filter(([ok]) => ok).length * 20, missing: checks.filter(([ok]) => !ok).map(([, m]) => m) };
}

// Which projects prove which skills.
function skillsMatrix(entries) {
  return SKILLS.map((skill) => {
    const projects = entries.filter((e) => e.skills.includes(skill)).map((e) => e.project).sort((a, b) => a - b);
    return { skill, projects, count: projects.length };
  });
}

// Sorted copy of the entries.
function sortEntries(entries, by) {
  const byTitle = (a, b) => a.title.localeCompare(b.title);
  const rules = {
    readiness: (a, b) => readiness(b).score - readiness(a).score || byTitle(a, b),
    level: (a, b) => b.level - a.level || a.project - b.project,
    title: byTitle,
  };
  return [...entries].sort(rules[by] || byTitle);
}

// The portfolio at a glance.
function portfolioSummary(entries) {
  const scores = entries.map((e) => readiness(e).score);
  return {
    entries: entries.length,
    ready: scores.filter((s) => s === 100).length,
    average: entries.length ? Math.round(scores.reduce((a, b) => a + b, 0) / entries.length) : 0,
    levels: [...new Set(entries.map((e) => e.level))].sort((a, b) => a - b),
    gaps: skillsMatrix(entries).filter((r) => r.count === 0).map((r) => r.skill),
  };
}

// The portfolio README.
function toMarkdown(entries) {
  // TODO (stage 3): '# Portfolio', then per entry: '## <title>', 'Project n · Level n · <skills joined with ", ">', the summary, and '- Tests: n', '- Accessibility checked: yes|no', '- Code: <repo>' (only with a repo); blocks separated by blank lines
  return "";
}

// One entry as a short case study.
function caseStudy(e) {
  // TODO (stage 3): '## <title>: case study', then '**Challenge:** …', '**What I built:** <summary>', '**What I learned:** …', '**Evidence:** n tests, accessibility checked|not yet checked, code at <repo>|code link to add'; blank lines between
  return "";
}

// The portfolio as a JSON file.
function exportPortfolio(entries) {
  // TODO (stage 3): JSON.stringify({ version: 1, entries }, null, 2)
  return "";
}

// Reads a portfolio file. Returns { entries, errors }.
function importPortfolio(text) {
  // TODO (stage 3): parse ('The file is not valid JSON.'); need version 1 and an entries array ('Not a portfolio file.'); keep valid entries (each checked against the ones kept so far), report 'Entry n (title): message' for the rest
  return { entries: [], errors: [] };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { SKILLS, ENTRIES, validateEntry, readiness, skillsMatrix, sortEntries, portfolioSummary, toMarkdown, caseStudy, exportPortfolio, importPortfolio };
}
