const splitBill = (total, people) => Math.ceil((total / people) * 100) / 100;
function check(label, actual, expected) {
  console.log(actual === expected ? "PASS" : "FAIL", label);
}
check("even split", splitBill(30, 3), 10);
check("rounds up", splitBill(10, 3), 3.34);
check("one person", splitBill(12.5, 1), 12.5);
