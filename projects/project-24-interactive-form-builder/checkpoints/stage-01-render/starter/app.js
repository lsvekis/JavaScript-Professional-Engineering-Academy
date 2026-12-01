// app.js · renders the field list and a live preview built with DOM methods. You write this file.

const $ = (id) => document.querySelector("#" + id);
let fields = SAMPLE_FIELDS;

// Draws the builder's field list.
function renderFields() {
  // TODO (stage 1): one <li> per field: its label and type, and Up, Down and Remove buttons with data-action and data-index (Up disabled on the first, Down on the last)
}

// Builds the live preview form from the field definitions.
function renderPreview() {
  // TODO (stage 1): rebuild #preview with createElement: a div.field per field with <label for> and an <input id="pv-…" type>; mark required with * and the required attribute; add a submit button
}

// Connects the builder.
function bindBuilder() {
  // TODO (stage 2): submit on #field-form adds a field (show the error or clear the form); one click listener on #fields handles up, down and remove
}

// Checks required fields when the preview is submitted.
function bindPreview() {
  // TODO (stage 3): preventDefault; list the labels of required fields that are empty (or unticked); show "Missing: …" or "Form is complete."
}

// Connects export and import.
function bindJson() {
  // TODO (stage 3): Export writes JSON.stringify(fields, null, 2) to #json; Import uses parseDefinition and either replaces fields or shows the error
}

function update() {
  renderFields();
  renderPreview();
}

update();
bindBuilder();
bindPreview();
bindJson();
