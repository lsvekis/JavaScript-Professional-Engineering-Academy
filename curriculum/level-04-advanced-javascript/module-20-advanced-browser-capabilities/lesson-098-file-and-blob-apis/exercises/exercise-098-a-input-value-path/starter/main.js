const input = document.querySelector("#file");
function describeChoice() {
  const name = input.value;
  return name ? "You chose " + name : "No file";
}
const t = new DataTransfer();
t.items.add(new File(["a,b"], "orders.csv", { type: "text/csv" }));
input.files = t.files;
console.log(describeChoice());
