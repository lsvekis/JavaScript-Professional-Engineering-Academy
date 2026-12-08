function bucket(userId) {
  let h = 2166136261;
  for (const ch of userId) { h ^= ch.charCodeAt(0); h = Math.imul(h, 16777619) >>> 0; }
  return h % 100;
}
const flags = { newCheckout: { enabled: true, percent: 25, allow: ["staff-1"] }, darkMode: { enabled: false, percent: 100, allow: [] } };
function isOn(flag, userId) {
  const f = flags[flag];
  if (!f || !f.enabled) return false;
  return f.allow.includes(userId) || bucket(userId) < f.percent;
}
const users = Array.from({ length: 1000 }, (_, i) => "user-" + i);
const on = users.filter((u) => isOn("newCheckout", u)).length;
console.log("newCheckout for", on, "of 1000 users (target 25%)");
console.log("same answer twice:", isOn("newCheckout", "user-42") === isOn("newCheckout", "user-42"));
console.log("staff override:", isOn("newCheckout", "staff-1"), "| darkMode:", isOn("darkMode", "user-1"));
