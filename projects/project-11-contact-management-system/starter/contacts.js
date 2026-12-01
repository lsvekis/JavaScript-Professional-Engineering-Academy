// contacts.js · contact logic. Pure functions that never change their inputs, so they can be tested.

// Adds a contact with the next id. Returns a new array; the original is unchanged.
function addContact(list, contact) {
  // TODO (stage 1): return a NEW array with the contact added and id = highest id + 1 (1 for an empty list)
  return list;
}

// The contact with an email (ignoring capitals), or undefined.
function findByEmail(list, email) {
  // TODO (stage 1): use find; compare emails in lower case; return undefined when there is no match
}

// A new array without the contact that has this id.
function removeById(list, id) {
  // TODO (stage 1): use filter to keep every contact whose id is different
  return list;
}

// Contacts whose name, email or company contains the query (ignoring capitals).
function searchContacts(list, query) {
  // TODO (stage 2): lower-case the query; keep contacts whose name, email or company includes it; an empty query keeps all
  return list;
}

// A sorted copy, by "name" or "company" (then name).
function sortContacts(list, key) {
  // TODO (stage 2): copy with spread, then sort with localeCompare on the key; ties keep name order
  return list;
}

// How many contacts work at each company.
function companyCounts(list) {
  // TODO (stage 2): reduce into an object: { Northwind: 2, Contoso: 2, ... }
  return {};
}

// A tidy copy of the form input.
function normalizeContact({ name, email, phone, company }) {
  // TODO (stage 3): trim every field, lower-case the email, and use ?? so missing phone or company become ""
  return arguments[0];
}

// Problems with a (normalized) contact. An empty object means it is valid.
function validateContact(contact, list) {
  // TODO (stage 3): return an object of messages: name required; email must contain @ and a dot after it; email must not already be in list
  return {};
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { addContact, findByEmail, removeById, searchContacts, sortContacts, companyCounts, normalizeContact, validateContact };
}
