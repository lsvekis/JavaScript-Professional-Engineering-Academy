// When a file is chosen (change event):
//  - reject files over 2000 bytes: #out shows "File too large"
//  - otherwise remove duplicate lines (keep the first), trim each line, drop empty lines
//  - create a text/csv Blob, set #download href to an object URL, download = "clean-" + file.name, and unhide it
//  - #out shows "<kept> lines kept, <removed> removed"
// A finished promise must resolve after the handler is done, so the test lines below can check the result.
const input = document.querySelector("#file");
const t = new DataTransfer();
t.items.add(new File(["a,1\n a,1\nb,2\n\nb,2\nc,3\n"], "list.csv", { type: "text/csv" }));
input.files = t.files;
input.dispatchEvent(new Event("change"));
await finished;
const link = document.querySelector("#download");
console.log(document.querySelector("#out").textContent);
console.log(link.download, link.hidden, link.href.startsWith("blob:"));
console.log(JSON.stringify(await (await fetch(link.href)).text()));
