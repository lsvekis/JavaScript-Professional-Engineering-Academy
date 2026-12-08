const worker = new Worker(URL.createObjectURL(new Blob([`
  onmessage = (e) => {
    const total = e.data.reduce((s, n) => s + n, 0);
    document.querySelector("#out").textContent = "Total: " + total;
  };
`], { type: "text/javascript" })));
const finished = new Promise((resolve) => {
  worker.onmessage = (e) => resolve(e.data);
  worker.onerror = (e) => { e.preventDefault(); resolve("worker error"); };
});
worker.postMessage([5, 10, 20]);
const reply = await finished;
if (typeof reply === "number") document.querySelector("#out").textContent = "Total: " + reply;
console.log(document.querySelector("#out").textContent);
worker.terminate();
