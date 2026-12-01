const contacts = [
  { id: 1, name: "Ada" },
  { id: 2, name: "Grace" },
  { id: 3, name: "Linus" }
];
function removeContact(id) {
  const i = contacts.findIndex((c) => c.id === id);
  if (i === -1) return false;
  contacts.splice(i, 1);
  return true;
}
removeContact(7);
console.log("Contacts:", contacts.map((c) => c.name).join(", "));
