const keys = {
  "key-dashboard": { scopes: ["orders:read"] },
  "key-warehouse": { scopes: ["orders:read", "orders:ship"] },
  "key-admin": { scopes: ["*"] }
};
function allowed(key, scope) {
  const k = keys[key];
  if (!k) return 401;
  return k.scopes.includes("*") || k.scopes.includes(scope) ? 200 : 403;
}
for (const [key, scope] of [["key-dashboard", "orders:read"], ["key-dashboard", "orders:refund"], ["key-warehouse", "orders:ship"], ["key-unknown", "orders:read"]]) console.log(key.padEnd(14), scope.padEnd(14), allowed(key, scope));
