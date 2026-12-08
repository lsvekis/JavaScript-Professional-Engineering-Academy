// app.js · draws the entry cards, the skills matrix, the summary, the Markdown and case-study previews, the add-entry form and import/export. You write this file.

const KEY = "jspa-portfolio";
const $ = (id) => document.querySelector("#" + id);
let entries = loadEntries();
let selectedId = entries[0] ? entries[0].id : null;
let nextId = 100;

// The entry cards.
function renderEntries() {
  $("entries").replaceChildren(...sortEntries(entries, $("sort").value).map((e) => {
    const r = readiness(e);
    const card = Object.assign(document.createElement("article"), { className: "card" });
    card.dataset.id = e.id;
    const bar = document.createElement("div");
    bar.className = "bar";
    bar.setAttribute("role", "progressbar");
    bar.setAttribute("aria-label", e.title + " readiness");
    bar.setAttribute("aria-valuemin", "0");
    bar.setAttribute("aria-valuemax", "100");
    bar.setAttribute("aria-valuenow", String(r.score));
    bar.append(Object.assign(document.createElement("span"), { style: "width:" + r.score + "%" }));
    const missing = Object.assign(document.createElement("ul"), { className: "missing" });
    missing.append(...r.missing.map((m) => Object.assign(document.createElement("li"), { textContent: m })));
    const b = Object.assign(document.createElement("button"), { type: "button", textContent: "Case study" });
    b.dataset.case = e.id;
    b.setAttribute("aria-label", "Case study for " + e.title);
    card.append(Object.assign(document.createElement("h3"), { textContent: e.title }), Object.assign(document.createElement("p"), { className: "small", textContent: "Project " + e.project + " · Level " + e.level + " · " + e.skills.join(", ") }), bar, Object.assign(document.createElement("p"), { className: "score", textContent: "Readiness " + r.score + "%" }), missing, b);
    return card;
  }));
}

// Skill choices for the form.
function renderSkillChoices() {
  $("f-skills").replaceChildren(Object.assign(document.createElement("legend"), { textContent: "Skills shown" }), ...SKILLS.map((s) => {
    const label = document.createElement("label");
    label.append(Object.assign(document.createElement("input"), { type: "checkbox", value: s }), " " + s);
    return label;
  }));
}

// The add-entry form.
function bindForm() {
  $("entry-form").addEventListener("submit", (event) => {
    event.preventDefault();
    const entry = {
      id: "e" + nextId,
      title: $("f-title").value.trim(),
      project: $("f-project").value === "" ? NaN : Number($("f-project").value),
      level: Number($("f-level").value),
      skills: [...$("f-skills").querySelectorAll("input:checked")].map((i) => i.value),
      summary: $("f-summary").value.trim(),
      challenge: "",
      learned: "",
      repo: $("f-repo").value.trim(),
      tests: Number($("f-tests").value || 0),
      a11yChecked: $("f-a11y").checked,
    };
    const errors = validateEntry(entry, entries);
    $("entry-errors").replaceChildren(...errors.map((e) => Object.assign(document.createElement("li"), { textContent: e })));
    if (errors.length) return;
    nextId += 1;
    entries = [...entries, entry];
    save();
    $("entry-form").reset();
    render();
  });
}

// The skills matrix.
function renderMatrix() {
  $("matrix").replaceChildren(...skillsMatrix(entries).map((r) => {
    const tr = document.createElement("tr");
    if (!r.count) tr.className = "gap";
    for (const v of [r.skill, r.projects.join(", ") || "—", String(r.count)]) tr.append(Object.assign(document.createElement("td"), { textContent: v }));
    return tr;
  }));
}

// The summary line.
function renderSummary() {
  const s = portfolioSummary(entries);
  $("summary").textContent = s.entries + " entries · " + s.ready + " ready · average readiness " + s.average + "% · levels " + s.levels.join(", ") + " · " + (s.gaps.length ? "gaps: " + s.gaps.join(", ") : "no gaps");
}

// Sorting.
function bindSort() {
  $("sort").addEventListener("change", renderEntries);
}

// The written portfolio.
function renderWriting() {
  $("readme").value = toMarkdown(sortEntries(entries, $("sort").value));
  const e = entries.find((x) => x.id === selectedId);
  $("case-study").value = e ? caseStudy(e) : "";
}

// Case studies, export and import.
function bindWriting() {
  $("entries").addEventListener("click", (event) => {
    const b = event.target.closest("[data-case]");
    if (!b) return;
    selectedId = b.dataset.case;
    renderWriting();
  });
  $("export").addEventListener("click", () => {
    $("io").value = exportPortfolio(entries);
    $("io-status").textContent = "Exported " + entries.length + " entries.";
  });
  $("import").addEventListener("click", () => {
    const r = importPortfolio($("io").value);
    if (r.entries.length) {
      entries = r.entries;
      selectedId = entries[0].id;
      save();
      render();
    }
    $("io-status").textContent = [r.entries.length ? "Imported " + r.entries.length + " entries." : "Nothing imported.", ...r.errors].join(" ");
  });
  $("sort").addEventListener("change", renderWriting);
}

// Saves the portfolio.
function save() {
  localStorage.setItem(KEY, exportPortfolio(entries));
}

// Loads the portfolio.
function loadEntries() {
  const saved = localStorage.getItem(KEY);
  const r = saved ? importPortfolio(saved) : { entries: [] };
  return r.entries.length ? r.entries : structuredClone(ENTRIES);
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
