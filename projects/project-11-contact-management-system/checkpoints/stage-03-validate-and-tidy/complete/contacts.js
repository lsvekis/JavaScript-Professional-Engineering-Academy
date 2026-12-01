// contacts.js · contact logic. Pure functions that never change their inputs, so they can be tested.

// Adds a contact with the next id. Returns a new array; the original is unchanged.
function addContact(list, contact) {
  const nextId = list.reduce((max, c) => Math.max(max, c.id), 0) + 1;
  return [...list, { ...contact, id: nextId }];
}

// The contact with an email (ignoring capitals), or undefined.
function findByEmail(list, email) {
  const wanted = email.toLowerCase();
  return list.find((c) => c.email.toLowerCase() === wanted);
}

// A new array without the contact that has this id.
function removeById(list, id) {
  return list.filter((c) => c.id !== id);
}

// Contacts whose name, email or company contains the query (ignoring capitals).
function searchContacts(list, query) {
  const q = query.trim().toLowerCase();
  if (q === "") return list;
  return list.filter((c) => [c.name, c.email, c.company].some((v) => v.toLowerCase().includes(q)));
}

// A sorted copy, by "name" or "company" (then name).
function sortContacts(list, key) {
  return [...list].sort((a, b) => a[key].localeCompare(b[key]) || a.name.localeCompare(b.name));
}

// How many contacts work at each company.
function companyCounts(list) {
  return list.reduce((counts, c) => {
    counts[c.company] = (counts[c.company] ?? 0) + 1;
    return counts;
  }, {});
}

// A tidy copy of the form input.
function normalizeContact({ name, email, phone, company }) {
  return { name: (name ?? "").trim(), email: (email ?? "").trim().toLowerCase(), phone: (phone ?? "").trim(), company: (company ?? "").trim() };
}

// Problems with a (normalized) contact. An empty object means it is valid.
function validateContact(contact, list) {
  const errors = {};
  if (contact.name === "") errors.name = "Enter a name.";
  const at = contact.email.indexOf("@");
  if (at < 1 || contact.email.indexOf(".", at) === -1) errors.email = "Enter a valid email address.";
  else if (findByEmail(list, contact.email)) errors.email = "That email is already in your contacts.";
  return errors;
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { addContact, findByEmail, removeById, searchContacts, sortContacts, companyCounts, normalizeContact, validateContact };
}
