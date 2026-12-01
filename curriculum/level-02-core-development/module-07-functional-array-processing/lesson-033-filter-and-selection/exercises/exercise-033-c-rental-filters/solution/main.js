const rentals = [
  { id: "A", beds: 2, price: 1400, pets: true },
  { id: "B", beds: 1, price: 1100, pets: false },
  { id: "C", beds: 3, price: 2100, pets: true },
  { id: "D", beds: 2, price: 1650, pets: true }
];
const hasBeds = (n) => (r) => r.beds >= n;
const underBudget = (max) => (r) => r.price < max;
const allowsPets = (r) => r.pets;
const matches = rentals.filter(hasBeds(2)).filter(underBudget(1700)).filter(allowsPets);
console.log(matches.map((r) => r.id).join(", "));
console.log(matches.every(allowsPets), matches.some(underBudget(1500)));
