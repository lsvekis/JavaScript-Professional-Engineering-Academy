function can(user, action, doc) {
  if (!user) return 401;
  const owns = doc.ownerId === user.id;
  switch (user.role) {
    case "admin": return 200;
    case "editor":
      if (action === "read" || action === "edit") return 200;
      if (action === "delete" && owns) return 200;
      break;
    case "viewer":
      if (action === "read" && (doc.published || owns)) return 200;
      break;
  }
  return 403;
}
const doc = { id: 1, ownerId: 5, published: false };
const cases = [[null, "read"], [{ id: 1, role: "admin" }, "delete"], [{ id: 2, role: "editor" }, "edit"], [{ id: 2, role: "editor" }, "delete"], [{ id: 5, role: "editor" }, "delete"], [{ id: 3, role: "viewer" }, "read"], [{ id: 5, role: "viewer" }, "read"], [{ id: 5, role: "viewer" }, "edit"]];
console.log(cases.map(([u, a]) => can(u, a, doc)).join(" "));
