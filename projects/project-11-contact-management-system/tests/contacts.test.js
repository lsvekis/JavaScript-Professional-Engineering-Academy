// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/data.js")), require(path.join(__dirname, "../solution/contacts.js")));
const { CONTACTS, addContact, companyCounts, findByEmail, normalizeContact, removeById, searchContacts, sortContacts, validateContact } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Adding gives the next id and a new array", () => {
  same((() => { const a = [{ id: 1, name: 'A' }, { id: 4, name: 'B' }]; const b = addContact(a, { name: 'C' }); return [b.length, b[2].id, a.length, a === b]; })(), [3, 5, 2, false]);
});
test("Stage 1: The first contact gets id 1", () => {
  same(addContact([], { name: 'A' })[0].id, 1);
});
test("Stage 1: Find by email ignores capitals", () => {
  same(findByEmail(CONTACTS, 'BEN.LIU@contoso.example').name, "Ben Liu");
});
test("Stage 1: No match is undefined", () => {
  same(findByEmail(CONTACTS, 'nobody@example.com') === undefined, true);
});
test("Stage 1: Remove by id does not change the original", () => {
  same([removeById(CONTACTS, 2).map((c) => c.id), CONTACTS.length], [[1, 3, 4, 5], 5]);
});
test("Stage 2: Search by company, ignoring capitals", () => {
  same(searchContacts(CONTACTS, 'CONTOSO').map((c) => c.name), ["Ben Liu", "Elena Rossi"]);
});
test("Stage 2: Search by part of a name or email; empty keeps all", () => {
  same([searchContacts(CONTACTS, 'pat').length, searchContacts(CONTACTS, '@northwind').length, searchContacts(CONTACTS, '  ').length], [1, 2, 5]);
});
test("Stage 2: Sort by company then name, without mutating", () => {
  same([sortContacts(CONTACTS, 'company').map((c) => c.id), CONTACTS[0].id], [[2, 5, 4, 1, 3], 1]);
});
test("Stage 2: Company counts", () => {
  same(companyCounts(CONTACTS), {"Northwind": 2, "Contoso": 2, "Fabrikam": 1});
});
test("Stage 3: Normalizing trims and lower-cases", () => {
  same(normalizeContact({ name: ' Fay Ito ', email: ' Fay@Tailspin.example ' }), {"name": "Fay Ito", "email": "fay@tailspin.example", "phone": "", "company": ""});
});
test("Stage 3: A valid contact has no errors", () => {
  same(validateContact({ name: 'Fay', email: 'fay@tailspin.example' }, CONTACTS), {});
});
test("Stage 3: Missing name and bad email", () => {
  same(validateContact({ name: '', email: 'fay.example' }, CONTACTS), {"name": "Enter a name.", "email": "Enter a valid email address."});
});
test("Stage 3: Duplicate email", () => {
  same(validateContact({ name: 'A', email: 'amara@northwind.example' }, CONTACTS).email, "That email is already in your contacts.");
});
test("Stage 3: An @ with no dot after it is invalid", () => {
  same(validateContact({ name: 'A', email: 'a.b@localhost' }, []).email, "Enter a valid email address.");
});
