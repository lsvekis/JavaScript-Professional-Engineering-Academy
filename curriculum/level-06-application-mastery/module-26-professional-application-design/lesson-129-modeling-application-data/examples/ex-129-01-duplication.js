const denormalised = [
  { booking: 1, member: "Ada", email: "ada@old.example", cls: "Yoga" },
  { booking: 2, member: "Ada", email: "ada@old.example", cls: "Pilates" }
];
denormalised[0].email = "ada@new.example";                        // updated in one place only
console.log("emails for Ada:", [...new Set(denormalised.filter((b) => b.member === "Ada").map((b) => b.email))]);
const members = { 1: { name: "Ada", email: "ada@old.example" } };
const bookings = [{ id: 1, memberId: 1, cls: "Yoga" }, { id: 2, memberId: 1, cls: "Pilates" }];
members[1].email = "ada@new.example";
console.log("normalised:", [...new Set(bookings.map((b) => members[b.memberId].email))]);
