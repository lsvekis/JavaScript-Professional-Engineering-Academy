const prices = { tea: 3, cake: 4 };
const map = new Map(Object.entries(prices));
map.set("scone", 2.5);
console.log(map.size);
console.log(Object.fromEntries(map));
console.log(JSON.stringify(map));
