const key = { scopes: ["orders:read"] };
function allowed(key, needed) {
  return key.scopes.some((s) => needed.startsWith(s.split(":")[0]));
}
for (const s of ["orders:read", "orders:delete"]) console.log(s + " -> " + (allowed(key, s) ? "allowed" : "denied"));
