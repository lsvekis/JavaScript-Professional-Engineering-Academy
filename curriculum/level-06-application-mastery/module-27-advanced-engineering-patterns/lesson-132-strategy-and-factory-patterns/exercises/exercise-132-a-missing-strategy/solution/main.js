const tax = { uk: (n) => n * 0.2, de: (n) => n * 0.19 };
function taxFor(country, amount) {
  const rule = tax[country];
  if (!rule) throw new Error("No tax rule for " + country);
  return rule(amount);
}
try { console.log(taxFor("fr", 100)); } catch (e) { console.log(e.message); }
