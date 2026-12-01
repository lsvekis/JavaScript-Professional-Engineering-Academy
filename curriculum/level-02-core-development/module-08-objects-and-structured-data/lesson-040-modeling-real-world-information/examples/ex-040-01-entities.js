const members = [{ id: "m1", name: "Ada" }, { id: "m2", name: "Linus" }];
const books = [{ id: "b1", title: "Dune" }, { id: "b2", title: "Emma" }];
const loans = [{ bookId: "b2", memberId: "m1" }];
for (const loan of loans) {
  const m = members.find((x) => x.id === loan.memberId);
  const b = books.find((x) => x.id === loan.bookId);
  console.log(`${m.name} borrowed ${b.title}`);
}
