function ticketPriceNested(age, isMember, day) {
  if (age !== undefined) {
    if (age >= 0) {
      if (age < 12) {
        return 5;
      } else {
        if (isMember) { return 8; } else { if (day === "Tue") { return 9; } else { return 12; } }
      }
    } else { throw new RangeError("age cannot be negative"); }
  } else { throw new TypeError("age is required"); }
}
function ticketPrice(age, isMember, day) {
  if (age === undefined) throw new TypeError("age is required");
  if (age < 0) throw new RangeError("age cannot be negative");
  if (age < 12) return 5;
  if (isMember) return 8;
  return day === "Tue" ? 9 : 12;
}
const cases = [[8, false, "Mon"], [30, true, "Mon"], [30, false, "Tue"], [30, false, "Sat"]];
console.log(cases.map((c) => ticketPrice(...c)).join(", "));
