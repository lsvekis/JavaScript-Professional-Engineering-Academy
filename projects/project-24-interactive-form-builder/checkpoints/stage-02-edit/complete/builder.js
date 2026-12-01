// builder.js · form configuration state. Pure functions over an array of field definitions.

const FIELD_TYPES = ["text", "email", "number", "checkbox"];
const SAMPLE_FIELDS = [
  { id: "name", label: "Name", type: "text", required: true },
  { id: "email", label: "Email", type: "email", required: true },
];

// An id made from a label: "Dietary needs!" → "dietary-needs".
function slugify(label) {
  return label.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
}

// Adds a field. Returns { ok: true, fields } or { ok: false, error }.
function addField(fields, label, type, required) {
  const clean = label.trim();
  if (clean === "") return { ok: false, error: "Enter a label." };
  if (!FIELD_TYPES.includes(type)) return { ok: false, error: "Choose a field type." };
  const id = slugify(clean);
  if (id === "" || fields.some((f) => f.id === id)) return { ok: false, error: "There is already a field called " + clean + "." };
  return { ok: true, fields: [...fields, { id, label: clean, type, required: !!required }] };
}

// Moves the field at index up (-1) or down (+1).
function moveField(fields, index, direction) {
  const target = index + direction;
  if (target < 0 || target >= fields.length) return fields;
  const copy = [...fields];
  [copy[index], copy[target]] = [copy[target], copy[index]];
  return copy;
}

// Removes a field.
function removeField(fields, id) {
  return fields.filter((f) => f.id !== id);
}

// Reads a definition from JSON text. Returns { ok: true, fields } or { ok: false, error }.
function parseDefinition(text) {
  // TODO (stage 3): JSON.parse in try/catch; must be an array of objects with string id and label, a known type and a boolean required
  return { ok: false, error: "Not written yet." };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { FIELD_TYPES, SAMPLE_FIELDS, slugify, addField, moveField, removeField, parseDefinition };
}
