function discountedTotal(total, code) {
  return code === "SAVE10" ? total * 0.9 : total;
}
let line = "report: ";
try {
  line += [100, 50].map((t) => discountedTotal(t, "SAVE10")).join(", ");
} catch (e) {
  line = e.name + ": " + e.message;
}
console.log(line);
