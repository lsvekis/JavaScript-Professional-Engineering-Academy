const hex = (buf) => [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, "0")).join("");
async function hashPassword(password, salt) {
  const key = await crypto.subtle.importKey("raw", new TextEncoder().encode(password), "PBKDF2", false, ["deriveBits"]);
  const bits = await crypto.subtle.deriveBits({ name: "PBKDF2", hash: "SHA-256", salt: new TextEncoder().encode(salt), iterations: 100000 }, key, 256);
  return salt + ":" + hex(bits);
}
async function verify(password, stored) { return (await hashPassword(password, stored.split(":")[0])) === stored; }
(async () => {
  const ada = await hashPassword("correct horse", "salt-a1");
  const sam = await hashPassword("correct horse", "salt-b2");
  console.log("same password, same hash?", ada === sam);
  console.log("stored:", ada.slice(0, 24) + "…");
  console.log("right password:", await verify("correct horse", ada));
  console.log("wrong password:", await verify("correct horsf", ada));
})();
