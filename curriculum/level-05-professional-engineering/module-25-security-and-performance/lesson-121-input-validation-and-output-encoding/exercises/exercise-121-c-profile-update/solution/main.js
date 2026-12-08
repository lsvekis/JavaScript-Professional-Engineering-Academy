function updateProfile(user, body) {
  const errors = [], changes = {};
  for (const [key, raw] of Object.entries(body)) {
    const value = typeof raw === "string" ? raw.trim() : raw;
    if (key === "displayName") {
      if (typeof value !== "string" || value.length < 1 || value.length > 40) errors.push("displayName must be 1-40 characters"); else changes.displayName = value;
    } else if (key === "bio") {
      if (typeof value !== "string" || value.length > 160) errors.push("bio must be at most 160 characters"); else changes.bio = value;
    } else if (key === "website") {
      if (value === null || value === "") changes.website = null;
      else if (typeof value !== "string" || !value.startsWith("https://")) errors.push("website must start with https://"); else changes.website = value;
    } else errors.push(key + " cannot be changed");
  }
  return errors.length ? { ok: false, errors } : { ok: true, user: { ...user, ...changes } };
}
const user = { id: 7, role: "member", displayName: "Ada", bio: "", website: null };
console.log(JSON.stringify(updateProfile(user, { displayName: "  Ada L. ", bio: "Engineer", website: "https://ada.example" })));
console.log(JSON.stringify(updateProfile(user, { role: "admin", website: "javascript:alert(1)" })));
console.log(user.displayName, user.role);
