const items = ["Lamp", "Rug", "Chair", "Desk"];
const removed = items.splice(1, 2);
console.log(removed);
console.log(items);
items.splice(1, 0, "Plant");
console.log(items);
