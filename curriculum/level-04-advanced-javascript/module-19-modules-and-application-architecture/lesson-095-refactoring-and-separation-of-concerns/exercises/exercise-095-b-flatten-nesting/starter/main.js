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
// Write ticketPrice(age, isMember, day) with guard clauses and no else.
// It must behave exactly like ticketPriceNested, including the errors.
const cases = [[8, false, "Mon"], [30, true, "Mon"], [30, false, "Tue"], [30, false, "Sat"]];
console.log(cases.map((c) => ticketPrice(...c)).join(", "));
