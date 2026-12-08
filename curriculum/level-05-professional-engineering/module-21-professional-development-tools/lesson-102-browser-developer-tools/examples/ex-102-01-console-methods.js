const users = [{ name: "Ada", role: "admin" }, { name: "Ben", role: "editor" }];
console.table(users);
console.group("Permissions check");
for (const u of users) {
  console.count("checked");
  console.assert(u.role === "admin", u.name + " is not an admin");
}
console.groupEnd();
console.warn("2 users checked");
