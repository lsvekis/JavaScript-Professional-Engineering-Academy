function total(label, ...amounts) {
  const sum = amounts.reduce((a, b) => a + b, 0);
  return `${label}: ${sum} (${amounts.length} items)`;
}
console.log(total("Lunch", 4, 6, 2));
console.log(total("Nothing"));
