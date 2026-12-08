function discountedTotal(total) {
  const code = document.querySelector("#code").value;
  return code === "SAVE10" ? total * 0.9 : total;
}
let line = "report: ";
try {
  line += [100, 50].map((t) => discountedTotal(t)).join(", ");
} catch (e) {
  line = e.name + ": " + e.message;
}
console.log(line);
