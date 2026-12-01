// data.js · fictional contacts for practice. Provided.
const CONTACTS = [
  { id: 1, name: "Amara Okafor", email: "amara@northwind.example", phone: "555-0101", company: "Northwind" },
  { id: 2, name: "Ben Liu", email: "ben.liu@contoso.example", phone: "555-0102", company: "Contoso" },
  { id: 3, name: "Carla Diaz", email: "carla@northwind.example", phone: "", company: "Northwind" },
  { id: 4, name: "Dev Patel", email: "dev@fabrikam.example", phone: "555-0104", company: "Fabrikam" },
  { id: 5, name: "Elena Rossi", email: "elena@contoso.example", phone: "555-0105", company: "Contoso" },
];

if (typeof module !== "undefined" && module.exports) {
  module.exports = { CONTACTS };
}
