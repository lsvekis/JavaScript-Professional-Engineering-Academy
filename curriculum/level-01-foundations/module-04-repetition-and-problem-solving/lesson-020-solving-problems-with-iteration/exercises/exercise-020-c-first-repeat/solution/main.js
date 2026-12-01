const tickets = ["T4", "T9", "T2", "T9", "T4"];
let repeated = "none";
for (let j = 1; j < tickets.length && repeated === "none"; j++) {
  for (let i = 0; i < j; i++) {
    if (tickets[i] === tickets[j]) {
      repeated = tickets[j];
      break;
    }
  }
}
console.log("First repeat:", repeated);
