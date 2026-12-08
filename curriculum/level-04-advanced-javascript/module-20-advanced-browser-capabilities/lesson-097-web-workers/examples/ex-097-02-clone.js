const worker = new Worker(URL.createObjectURL(new Blob([`
  onmessage = (e) => {
    const d = e.data;
    postMessage({ items: d.items.length, when: d.when instanceof Date, map: d.tags instanceof Map, name: d.name });
  };
`], { type: "text/javascript" })));
const ask = (data) => new Promise((resolve) => { worker.onmessage = (e) => resolve(e.data); worker.postMessage(data); });
const order = { name: "ord-1", items: ["lamp"], when: new Date(0), tags: new Map([["gift", true]]) };
const pending = ask(order);
order.items.push("pen", "mug");
console.log(await pending);
try { worker.postMessage({ run: () => 1 }); } catch (e) { console.log(e.name); }
worker.terminate();
