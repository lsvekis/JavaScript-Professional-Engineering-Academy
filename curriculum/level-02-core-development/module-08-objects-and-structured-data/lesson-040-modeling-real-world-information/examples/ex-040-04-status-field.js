const loans = [
  { id: 1, status: "active", due: "2026-12-01" },
  { id: 2, status: "returned", due: "2026-11-20" },
  { id: 3, status: "active", due: "2026-11-25" }
];
const today = "2026-11-30";
const overdue = loans.filter((l) => l.status === "active" && l.due < today).map((l) => l.id);
console.log(overdue);
