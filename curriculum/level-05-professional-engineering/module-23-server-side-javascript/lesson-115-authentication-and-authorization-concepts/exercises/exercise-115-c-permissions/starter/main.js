// can(user, action, doc) -> 200, 401 or 403
//   no user                              -> 401
//   role "admin"                         -> 200 for every action
//   role "editor": "read", "edit"        -> 200 for any doc; "delete" only when doc.ownerId === user.id
//   role "viewer": "read"                -> 200 only when doc.published or doc.ownerId === user.id
//   anything else                        -> 403
const doc = { id: 1, ownerId: 5, published: false };
const cases = [[null, "read"], [{ id: 1, role: "admin" }, "delete"], [{ id: 2, role: "editor" }, "edit"], [{ id: 2, role: "editor" }, "delete"], [{ id: 5, role: "editor" }, "delete"], [{ id: 3, role: "viewer" }, "read"], [{ id: 5, role: "viewer" }, "read"], [{ id: 5, role: "viewer" }, "edit"]];
console.log(cases.map(([u, a]) => can(u, a, doc)).join(" "));
