// app.js · draws the entry cards, the skills matrix, the summary, the Markdown and case-study previews, the add-entry form and import/export. You write this file.

const KEY = "jspa-portfolio";
const $ = (id) => document.querySelector("#" + id);
let entries = loadEntries();
let selectedId = entries[0] ? entries[0].id : null;
let nextId = 100;

// The entry cards.
function renderEntries() {
  // TODO (stage 1): a .card per entry (in sortEntries order by #sort): title, 'Project n · Level n', skills, a role=progressbar readiness bar with aria-valuenow, 'Readiness n%', the missing list (.missing) and a 'Case study' button (data-case)
}

// Skill choices for the form.
function renderSkillChoices() {
  // TODO (stage 1): a checkbox per SKILLS item inside #f-skills (value = skill), after the legend
}

// The add-entry form.
function bindForm() {
  // TODO (stage 1): build an entry from the form (project, level and tests as numbers; empty project → NaN), validateEntry against entries, show errors or add it with id 'e' + nextId, save, reset and render
}

// The skills matrix.
function renderMatrix() {
  // TODO (stage 2): a row per skillsMatrix row: skill, project numbers ('—' and class gap when none), count
}

// The summary line.
function renderSummary() {
  // TODO (stage 2): '5 entries · 2 ready · average readiness 88% · levels 3, 4, 5, 6 · gaps: Performance' (or 'no gaps')
}

// Sorting.
function bindSort() {
  // TODO (stage 2): #sort change → renderEntries
}

// The written portfolio.
function renderWriting() {
  // TODO (stage 3): #readme gets toMarkdown(entries in the current sort order); #case-study gets caseStudy of the selected entry
}

// Case studies, export and import.
function bindWriting() {
  // TODO (stage 3): Case study buttons select an entry and render the writing; Export fills #io; Import runs importPortfolio, replaces the entries when any are valid and reports 'Imported n entries.' (or 'Nothing imported.') plus the errors
}

// Saves the portfolio.
function save() {
  // TODO (stage 3): write exportPortfolio(entries) to KEY
}

// Loads the portfolio.
function loadEntries() {
  // TODO (stage 3): read KEY with importPortfolio; fall back to a copy of ENTRIES
  return structuredClone(ENTRIES);
}

function render() {
  renderEntries();
  renderMatrix();
  renderSummary();
  renderWriting();
}
renderSkillChoices();
bindForm();
bindSort();
bindWriting();
render();
