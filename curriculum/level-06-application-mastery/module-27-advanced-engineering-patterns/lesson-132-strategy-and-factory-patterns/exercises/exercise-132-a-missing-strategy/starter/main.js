const tax = { uk: (n) => n * 0.2, de: (n) => n * 0.19 };
function taxFor(country, amount) {
  return tax[country](amount);
}
try { console.log(taxFor("fr", 100)); } catch (e) { console.log(e.constructor.name); }
