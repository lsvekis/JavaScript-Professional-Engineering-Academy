const tickets = [
  { id: 1, status: "open" },
  { id: 2, status: "closed" },
  { id: 3, status: "open" }
];
const open = tickets.filter((t) => t.status === "open");
console.log(open.length, tickets[1].status);
