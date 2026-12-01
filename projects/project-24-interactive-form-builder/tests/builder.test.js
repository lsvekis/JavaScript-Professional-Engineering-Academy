// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/builder.js")));
const { FIELD_TYPES, SAMPLE_FIELDS, addField, moveField, parseDefinition, removeField, slugify } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Slugs", () => {
  same([slugify('Dietary needs!'), slugify('  E-mail  Address '), slugify('???')], ["dietary-needs", "e-mail-address", ""]);
});
test("Stage 2: Adding a field", () => {
  same(addField(SAMPLE_FIELDS, ' Age ', 'number', false).fields[2], {"id": "age", "label": "Age", "type": "number", "required": false});
});
test("Stage 2: Refusing bad fields", () => {
  same([addField(SAMPLE_FIELDS, '', 'text').error, addField(SAMPLE_FIELDS, 'Colour', 'colour').error, addField(SAMPLE_FIELDS, 'EMAIL', 'text').error], ["Enter a label.", "Choose a field type.", "There is already a field called EMAIL."]);
});
test("Stage 2: Moving and removing", () => {
  same([moveField(SAMPLE_FIELDS, 1, -1).map((f) => f.id), moveField(SAMPLE_FIELDS, 0, -1) === SAMPLE_FIELDS, removeField(SAMPLE_FIELDS, 'name').map((f) => f.id), SAMPLE_FIELDS[0].id], [["email", "name"], true, ["email"], "name"]);
});
test("Stage 3: Importing JSON", () => {
  same([parseDefinition(JSON.stringify(SAMPLE_FIELDS)).ok, parseDefinition('{oops').error, parseDefinition('[{"id":"a"}]').error], [true, "That is not valid JSON.", "The JSON is not a list of fields."]);
});
