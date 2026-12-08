const key = { scopes: ["orders:read"] };
function allowed(key, needed) {
  return key.scopes.some((s) => s === needed || s === "*");
}
for (const s of ["orders:read", "orders:delete"]) console.log(s + " -> " + (allowed(key, s) ? "allowed" : "denied"));
