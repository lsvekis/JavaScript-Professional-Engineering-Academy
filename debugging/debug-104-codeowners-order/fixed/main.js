const rules = [["/web/", "@frontend"], ["/web/payments/", "@payments"]];
function owner(path) {
  let who = null;
  for (const [prefix, team] of rules) if (("/" + path).startsWith(prefix)) who = team;
  return who;
}
console.log("web/payments/card.js -> " + owner("web/payments/card.js"));
