const count = 1;
const total = 0;
const badge = `${count} ${count === 1 ? "item" : "items"}`;
const totalLabel = total === 0 ? "Free" : "$" + total;
console.log(`${badge} | ${totalLabel}`);
