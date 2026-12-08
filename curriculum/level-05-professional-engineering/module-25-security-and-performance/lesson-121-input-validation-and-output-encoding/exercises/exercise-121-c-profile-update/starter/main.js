// updateProfile(user, body) returns { ok: true, user: newUser } or { ok: false, errors: [...] }
//   Allowed fields only: displayName (string, 1-40 chars after trim), bio (string, max 160), website (optional, must start with https://)
//   Any other field in body -> error "<field> cannot be changed"
//   Strings are trimmed. The original user object must not be mutated.
const user = { id: 7, role: "member", displayName: "Ada", bio: "", website: null };
console.log(JSON.stringify(updateProfile(user, { displayName: "  Ada L. ", bio: "Engineer", website: "https://ada.example" })));
console.log(JSON.stringify(updateProfile(user, { role: "admin", website: "javascript:alert(1)" })));
console.log(user.displayName, user.role);
