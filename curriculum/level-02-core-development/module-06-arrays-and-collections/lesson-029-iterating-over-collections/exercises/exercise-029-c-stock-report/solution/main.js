const stock = [
  { item: "Pens", qty: 40, min: 20 },
  { item: "Paper", qty: 5, min: 10 },
  { item: "Tape", qty: 2, min: 5 },
  { item: "Glue", qty: 12, min: 5 }
];
const low = [];
for (const s of stock) {
  if (s.qty < s.min) low.push(s.item);
  if (low.length > 5) break;
}
console.log("Reorder:", low.join(", "));
