const source = `
  onmessage = (event) => {
    const { from, to } = event.data;
    let count = 0;
    for (let n = from; n <= to; n++) {
      let prime = n > 1;
      for (let d = 2; d * d <= n; d++) if (n % d === 0) { prime = false; break; }
      if (prime) count++;
    }
    postMessage({ count });
  };
`;
const worker = new Worker(URL.createObjectURL(new Blob([source], { type: "text/javascript" })));
const reply = new Promise((resolve) => worker.addEventListener("message", (e) => resolve(e.data), { once: true }));
worker.postMessage({ from: 1, to: 100000 });
console.log("message sent; the page is still free");
const { count } = await reply;
document.querySelector("#status").textContent = count + " primes below 100,000";
console.log(document.querySelector("#status").textContent);
worker.terminate();
