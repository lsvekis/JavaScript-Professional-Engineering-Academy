const source = `
  onmessage = (e) => {
    const words = e.data.toLowerCase().match(/[a-z']+/g) || [];
    const counts = {};
    for (const w of words) counts[w] = (counts[w] || 0) + 1;
    postMessage(counts);
  };
`;
// countWords(text) returns a promise for the counts object.
// Create ONE worker from source and reuse it; resolve with the reply.
const counts = await countWords("The cat and the hat. The end!");
console.log(counts.the, counts.cat, Object.keys(counts).length);
