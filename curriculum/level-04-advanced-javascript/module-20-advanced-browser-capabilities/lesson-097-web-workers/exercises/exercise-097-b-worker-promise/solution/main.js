const source = `
  onmessage = (e) => {
    const words = e.data.toLowerCase().match(/[a-z']+/g) || [];
    const counts = {};
    for (const w of words) counts[w] = (counts[w] || 0) + 1;
    postMessage(counts);
  };
`;
const worker = new Worker(URL.createObjectURL(new Blob([source], { type: "text/javascript" })));
function countWords(text) {
  return new Promise((resolve) => {
    worker.addEventListener("message", (e) => resolve(e.data), { once: true });
    worker.postMessage(text);
  });
}
const counts = await countWords("The cat and the hat. The end!");
console.log(counts.the, counts.cat, Object.keys(counts).length);
