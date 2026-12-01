// builder.js · form configuration state. Pure functions over an array of field definitions.

const FIELD_TYPES = ["text", "email", "number", "checkbox"];
const SAMPLE_FIELDS = [
  { id: "name", label: "Name", type: "text", required: true },
  { id: "email", label: "Email", type: "email", required: true },
];

// An id made from a label: "Dietary needs!" → "dietary-needs".
function slugify(label) {
  // TODO (stage 1): lower-case, replace every run of characters that are not a–z or 0–9 with -, trim - from the ends
  return "";
}

// Adds a field. Returns { ok: true, fields } or { ok: false, error }.
function addField(fields, label, type, required) {
  // TODO (stage 2): trim the label; error if empty, if the type is unknown or if the slug is already used; otherwise a new array with { id, label, type, required }
  return { ok: false, error: "Not written yet." };
}

// Moves the field at index up (-1) or down (+1).
function moveField(fields, index, direction) {
  // TODO (stage 2): swap the field at index with its neighbour (direction -1 or +1) in a copy; return the same array when it would leave the ends
  return fields;
}

// Removes a field.
function removeField(fields, id) {
  // TODO (stage 2): filter out the field with this id
  return fields;
}

// Reads a definition from JSON text. Returns { ok: true, fields } or { ok: false, error }.
function parseDefinition(text) {
  // TODO (stage 3): JSON.parse in try/catch; must be an array of objects with string id and label, a known type and a boolean required
  return { ok: false, error: "Not written yet." };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { FIELD_TYPES, SAMPLE_FIELDS, slugify, addField, moveField, removeField, parseDefinition };
}
