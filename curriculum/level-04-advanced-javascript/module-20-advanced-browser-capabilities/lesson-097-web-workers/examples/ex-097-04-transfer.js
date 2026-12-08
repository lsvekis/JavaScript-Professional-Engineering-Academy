const worker = new Worker(URL.createObjectURL(new Blob([`
  onmessage = (e) => {
    const bytes = new Uint8Array(e.data);
    for (let i = 0; i < bytes.length; i++) bytes[i] = 255 - bytes[i];
    postMessage(e.data, [e.data]);
  };
`], { type: "text/javascript" })));
const pixels = new Uint8Array([0, 100, 200, 255]);
const back = new Promise((resolve) => { worker.onmessage = (e) => resolve(new Uint8Array(e.data)); });
worker.postMessage(pixels.buffer, [pixels.buffer]);
console.log("after sending, page length:", pixels.byteLength);
console.log("inverted:", Array.from(await back));
worker.terminate();
