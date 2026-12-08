const input = document.querySelector("#file");
function describeChoice() {
  const file = input.files[0];
  return file ? "You chose " + file.name + " (" + file.size + " bytes)" : "No file";
}
const t = new DataTransfer();
t.items.add(new File(["a,b"], "orders.csv", { type: "text/csv" }));
input.files = t.files;
console.log(describeChoice());
