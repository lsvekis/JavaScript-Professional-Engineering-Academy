// Generates README and documentation files from the canonical JSON content, so docs never drift from the source.
// Usage: node scripts/generate-docs.mjs
import fs from "node:fs";
import path from "node:path";
import { loadAll, readJSON, exists, ROOT } from "./lib/content.mjs";

const { man, lessons, debugging, projects } = loadAll();
const SITE = "https://discoveryvip.com/javascript-professional-academy/";
const w = (rel, text) => { const f = path.join(ROOT, rel); fs.mkdirSync(path.dirname(f), { recursive: true }); fs.writeFileSync(f, text.trimEnd() + "\n"); };
const list = (a) => a.map((x) => "- " + x).join("\n");
const olist = (a) => a.map((x, i) => `${i + 1}. ${x}`).join("\n");
const modById = Object.fromEntries(man.modules.map((m) => [m.id, m]));
const lessonById = Object.fromEntries(man.lessons.map((l) => [l.id, l]));
const levelByNum = Object.fromEntries(man.levels.map((l) => [l.number, l]));
let count = 0;

// ---------- lessons and exercises
for (const L of lessons) {
  const m = modById[L.module];
  w(L.path + "/README.md", `# Lesson ${L.number}: ${L.title}

Level ${L.level} (${levelByNum[L.level].title}) · Module ${m.number}: ${m.title} · about ${L.estimatedMinutes} minutes

Online: ${SITE}lessons/${L.slug}/

## Objective

${L.objective}

## Prerequisites

${list(L.prerequisites.map((p) => (lessonById[p] ? `Lesson ${lessonById[p].number}: ${lessonById[p].title}` : p)))}

## Summary

${list(L.summary)}

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
${L.examples.map((e) => `| ${e.id} | ${e.title} | ${e.env === "dom" ? "browser page" : "console"} | \`${Object.values(e.files).join("`, `")}\` |`).join("\n")}

Run a console example with Node.js: \`node examples/<file>.js\`. Open browser examples (with an \`.html\` file) in a browser.

## Exercises

${L.exerciseData.map((x) => `- **${x.id}** (type ${x.type}): ${x.title} · \`${path.relative(L.path, x.dir)}/\``).join("\n")}

## Debugging investigation

${L.debugging ? `\`debugging/${debugging.find((d) => d.id === L.debugging)?.dir.split("/")[1] || L.debugging}/\`` : "None for this lesson."}

## Files

- \`lesson.json\`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- \`examples/\`: runnable example source files
- \`exercises/\`: starter, solution and tests for each exercise
`);
  count++;
  for (const x of L.exerciseData) {
    w(x.dir + "/README.md", `# ${x.id}: ${x.title}

Type ${x.type} (${{ A: "explore and modify", B: "complete the implementation", C: "build independently" }[x.type]}) · Lesson ${L.number}: ${L.title}

## Objective

${x.objective}

## Instructions

${olist(x.instructions)}

## Sample input

${x.sampleInput}

## Expected output

\`\`\`text
${x.expectedOutput}
\`\`\`

## Hints

${olist(x.hints)}

## Files

- \`starter/main.js\`: where you start
- \`solution/main.js\`: one correct solution (try first!)
- \`tests/tests.json\`: the automated checks the website runs

Run locally: \`node starter/main.js\` and compare with the expected output. The tests run in the browser on the lesson page.
`);
    count++;
  }
}

// ---------- debugging
for (const d of debugging) {
  w(d.dir + "/README.md", `# ${d.id}: ${d.title}

Category: ${d.category} · Lesson: ${lessonById[d.lesson] ? lessonById[d.lesson].number + " " + lessonById[d.lesson].title : d.lesson}

## Problem

${d.problem}

## Reproduce

${olist(d.reproduce)}

**Expected:** ${d.expected}

**Actual:** ${d.actual}

## Files

- \`broken/main.js\`: the code with the bug
- \`fixed/main.js\`: the corrected code (investigate first)
- \`tests/tests.json\`: the checks: they fail on broken code and pass on the fix
`);
  count++;
}

// ---------- projects
for (const p of projects) {
  const P = man.projects.find((x) => x.id === p.id);
  const a = p.architecture;
  w(p.path + "/README.md", `# Project ${P.number}: ${p.title}

Level ${p.level} (${levelByNum[p.level].title}) · ${p.runtime === "browser" ? "Browser application" : p.runtime} · version ${p.version}

Online with a guided build studio: ${SITE}projects/${P.slug}/

${p.summary}

${p.recurring ? "> " + p.recurring + "\n" : ""}
## Quick start

1. Open \`solution/index.html\` in a browser to see the finished application.
2. Start from \`starter/\`, or from any stage in \`checkpoints/\`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: \`node --test\` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
${p.stages.map((s) => `| ${s.n} | ${s.title} | ${s.goal} | ${s.env === "dom" ? "browser page" : "console"} |`).join("\n")}

Every stage folder holds \`starter/\`, \`complete/\` and \`tests.json\`. Stages are preserved separately.

## Folder structure

\`\`\`text
${P.slug}/
  README.md            this file
  requirements.md      problem, user stories, requirements, acceptance criteria
  architecture.md      layers, files and data flow
  prompts.md           AI development prompts
  project.json         canonical metadata (the website is built from it)
  starter/             where you begin
  checkpoints/         stage-NN-*/starter, complete, tests.json
  solution/            the finished application
  tests/               Node.js unit tests (node --test)
  sample-data/         fictional data used by the project
${exists(p.path + "/screenshots") ? "  screenshots/         captured from the solution by the browser tests\n" : ""}\`\`\`

## Troubleshooting

${p.troubleshooting.map((t) => `- **${t.problem}** ${t.fix}`).join("\n")}

## Extension challenges

${olist(p.extensions)}

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
`);
  w(p.path + "/requirements.md", `# ${p.title}: requirements

## Problem

${p.problem}

## User stories

${list(p.userStories)}

## Functional requirements

${olist(p.requirements)}

## Acceptance criteria

${list(p.acceptance.map((x) => "[ ] " + x))}
`);
  w(p.path + "/architecture.md", `# ${p.title}: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
${a.layers.map((l) => `| ${l.name} | \`${l.file}\` | ${l.role} |`).join("\n")}

## Data flow

\`\`\`text
${a.flow}
\`\`\`

## Testing strategy

- Logic: \`${p.tests.node}\` runs the pure functions in Node.js (\`node --test\`).
- Interface: each stage's \`tests.json\` runs in the browser studio (${p.tests.browser}).
`);
  w(p.path + "/prompts.md", `# ${p.title}: AI development prompts

Each prompt states context, task, constraints, expected behaviour and how to test the answer. Paste into the AI assistant you use, then verify every suggestion by running the tests.

${p.prompts.map((x, i) => `## Prompt ${i + 1}\n\n\`\`\`text\n${x}\n\`\`\``).join("\n\n")}
`);
  count += 4;
}

// ---------- indexes
w("curriculum/README.md", `# Curriculum

${man.levels.map((lv) => `## Level ${lv.number}: ${lv.title}

${lv.modules.map((mid) => { const m = modById[mid]; return `### Module ${m.number}: ${m.title}\n\n${m.lessons.map((id) => { const l = lessonById[id], ok = lessons.some((x) => x.id === id); return `- Lesson ${l.number}: ${ok ? `[${l.title}](${path.relative("curriculum", l.path)}/)` : l.title + " (not built yet)"}`; }).join("\n")}`; }).join("\n\n")}`).join("\n\n")}
`);
w("projects/README.md", `# Projects

${man.levels.map((lv) => `## Level ${lv.number}: ${lv.title}\n\n${lv.projects.map((pid) => { const P = man.projects.find((x) => x.id === pid), ok = projects.some((x) => x.id === pid); return `- Project ${P.number}: ${ok ? `[${P.title}](${P.slug}/)` : P.title + " (not built yet)"}`; }).join("\n")}`).join("\n\n")}
`);
w("debugging/README.md", `# Debugging investigations\n\n${debugging.map((d) => `- [${d.id}: ${d.title}](${d.dir.split("/")[1]}/) · ${d.category}`).join("\n")}\n`);
count += 3;
console.log(`Generated ${count} documentation files.`);
