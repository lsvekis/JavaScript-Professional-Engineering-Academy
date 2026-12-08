const signatures = { "89504e47": "PNG image", "47494638": "GIF image", "25504446": "PDF document" };
async function identify(blob) {
  const head = new Uint8Array(await blob.slice(0, 4).arrayBuffer());
  const hex = Array.from(head, (b) => b.toString(16).padStart(2, "0")).join("");
  return signatures[hex] || "unknown (" + hex + ")";
}
const png = new Blob([new Uint8Array([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a, 0, 0, 0, 0])]);
const pdf = new Blob(["%PDF-1.7 ..."]);
const fake = new File(["hello"], "photo.png", { type: "image/png" });
for (const b of [png, pdf, fake]) console.log(await identify(b));
console.log(png.size, png.slice(4).size);
