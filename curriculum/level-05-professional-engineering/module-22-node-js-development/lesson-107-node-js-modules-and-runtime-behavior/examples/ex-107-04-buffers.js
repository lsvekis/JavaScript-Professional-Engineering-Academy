// In Node.js: Buffer.from("café", "utf8")
const encoder = new TextEncoder(), decoder = new TextDecoder();
for (const word of ["cafe", "café", "🙂"]) {
  const bytes = encoder.encode(word);
  console.log(word.padEnd(5), "length", word.length, "bytes", bytes.length, [...bytes].map((b) => b.toString(16)).join(" "));
}
console.log(decoder.decode(new Uint8Array([0x68, 0x69])));
