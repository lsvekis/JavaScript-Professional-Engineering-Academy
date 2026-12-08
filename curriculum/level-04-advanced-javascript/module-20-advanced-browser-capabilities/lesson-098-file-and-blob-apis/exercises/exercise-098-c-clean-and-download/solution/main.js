let done;
const finished = new Promise((r) => (done = r));
const input = document.querySelector("#file");
const out = document.querySelector("#out");
input.addEventListener("change", async () => {
  const file = input.files[0];
  if (!file) return done();
  if (file.size > 2000) { out.textContent = "File too large"; return done(); }
  const lines = (await file.text()).replace(/\n$/, "").split("\n").map((l) => l.trim());
  const kept = [...new Set(lines.filter((l) => l))];
  const blob = new Blob([kept.join("\n") + "\n"], { type: "text/csv" });
  const link = document.querySelector("#download");
  link.href = URL.createObjectURL(blob);
  link.download = "clean-" + file.name;
  link.hidden = false;
  out.textContent = kept.length + " lines kept, " + (lines.length - kept.length) + " removed";
  done();
});
const t = new DataTransfer();
t.items.add(new File(["a,1\n a,1\nb,2\n\nb,2\nc,3\n"], "list.csv", { type: "text/csv" }));
input.files = t.files;
input.dispatchEvent(new Event("change"));
await finished;
const link = document.querySelector("#download");
console.log(document.querySelector("#out").textContent);
console.log(link.download, link.hidden, link.href.startsWith("blob:"));
console.log(JSON.stringify(await (await fetch(link.href)).text()));
