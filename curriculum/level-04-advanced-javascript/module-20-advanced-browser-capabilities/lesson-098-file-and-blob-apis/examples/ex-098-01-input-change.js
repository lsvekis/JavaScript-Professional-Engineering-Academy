const input = document.querySelector("#file");
input.addEventListener("change", async () => {
  const [file] = input.files;
  if (!file) return;
  const text = await file.text();
  const rows = text.trim().split("\n").slice(1);
  document.querySelector("#out").textContent = file.name + ": " + rows.length + " rows";
  console.log(document.querySelector("#out").textContent);
});
// Simulate a person choosing a file (in your browser they would use the picker)
const picked = new File(["product,price\nlamp,24.99\nmug,9.75\npen,3.25\n"], "prices.csv", { type: "text/csv" });
const transfer = new DataTransfer();
transfer.items.add(picked);
input.files = transfer.files;
input.dispatchEvent(new Event("change"));
await new Promise((r) => setTimeout(r, 50));
console.log(input.files.length, input.files[0].name);
