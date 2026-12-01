// app.js · renders the field list and a live preview built with DOM methods. You write this file.

const $ = (id) => document.querySelector("#" + id);
let fields = SAMPLE_FIELDS;

// Draws the builder's field list.
function renderFields() {
  $("fields").innerHTML = "";
  fields.forEach((f, i) => {
    const li = document.createElement("li");
    const text = document.createElement("span");
    text.textContent = f.label + " · " + f.type + (f.required ? " · required" : "");
    const actions = document.createElement("span");
    for (const [action, label, disabled] of [["up", "Up", i === 0], ["down", "Down", i === fields.length - 1], ["remove", "Remove", false]]) {
      const b = document.createElement("button");
      b.type = "button"; b.className = "secondary"; b.textContent = label;
      b.dataset.action = action; b.dataset.index = i; b.disabled = disabled;
      b.setAttribute("aria-label", label + " " + f.label);
      actions.append(b);
    }
    li.append(text, actions);
    $("fields").append(li);
  });
}

// Builds the live preview form from the field definitions.
function renderPreview() {
  const form = $("preview");
  form.innerHTML = "";
  for (const f of fields) {
    const wrap = document.createElement("div");
    wrap.className = "field";
    const label = document.createElement("label");
    label.htmlFor = "pv-" + f.id;
    label.textContent = f.label;
    if (f.required) { const star = document.createElement("span"); star.className = "req"; star.textContent = " *"; star.setAttribute("aria-hidden", "true"); label.append(star); }
    const input = document.createElement("input");
    input.id = "pv-" + f.id;
    input.name = f.id;
    input.type = f.type;
    input.required = f.required;
    if (f.type === "checkbox") wrap.append(input, label); else wrap.append(label, input);
    form.append(wrap);
  }
  const submit = document.createElement("button");
  submit.textContent = "Submit";
  form.append(submit);
}

// Connects the builder.
function bindBuilder() {
  $("field-form").addEventListener("submit", (event) => {
    event.preventDefault();
    const r = addField(fields, $("f-label").value, $("f-type").value, $("f-required").checked);
    $("builder-error").textContent = r.ok ? "" : r.error;
    if (!r.ok) return;
    fields = r.fields;
    event.target.reset();
    update();
  });
  $("fields").addEventListener("click", (event) => {
    const b = event.target.closest("button[data-action]");
    if (!b) return;
    const i = Number(b.dataset.index);
    if (b.dataset.action === "up") fields = moveField(fields, i, -1);
    if (b.dataset.action === "down") fields = moveField(fields, i, 1);
    if (b.dataset.action === "remove") fields = removeField(fields, fields[i].id);
    update();
  });
}

// Checks required fields when the preview is submitted.
function bindPreview() {
  $("preview").addEventListener("submit", (event) => {
    event.preventDefault();
    const missing = fields.filter((f) => {
      if (!f.required) return false;
      const input = $("pv-" + f.id);
      return f.type === "checkbox" ? !input.checked : input.value.trim() === "";
    });
    $("preview-status").textContent = missing.length ? "Missing: " + missing.map((f) => f.label).join(", ") : "Form is complete.";
  });
}

// Connects export and import.
function bindJson() {
  $("export").addEventListener("click", () => {
    $("json").value = JSON.stringify(fields, null, 2);
    $("json-status").textContent = "Exported " + fields.length + " fields.";
  });
  $("import").addEventListener("click", () => {
    const r = parseDefinition($("json").value);
    $("json-status").textContent = r.ok ? "Imported " + r.fields.length + " fields." : r.error;
    if (r.ok) { fields = r.fields; update(); }
  });
}

function update() {
  renderFields();
  renderPreview();
}

update();
bindBuilder();
bindPreview();
bindJson();
