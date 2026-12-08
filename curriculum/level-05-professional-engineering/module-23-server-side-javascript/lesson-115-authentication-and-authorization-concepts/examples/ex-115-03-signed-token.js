const enc = new TextEncoder();
const b64 = (bytes) => btoa(String.fromCharCode(...new Uint8Array(bytes))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
async function hmac(secret, text) {
  const key = await crypto.subtle.importKey("raw", enc.encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  return b64(await crypto.subtle.sign("HMAC", key, enc.encode(text)));
}
const SECRET = "practice-secret-not-for-production";
async function issue(payload) { const body = btoa(JSON.stringify(payload)); return body + "." + await hmac(SECRET, body); }
async function check(token) {
  const [body, sig] = token.split(".");
  if (sig !== await hmac(SECRET, body)) return "rejected: bad signature";
  const data = JSON.parse(atob(body));
  return "accepted: user " + data.sub + " role " + data.role;
}
(async () => {
  const token = await issue({ sub: 7, role: "staff" });
  console.log(await check(token));
  const tampered = btoa(JSON.stringify({ sub: 7, role: "admin" })) + "." + token.split(".")[1];
  console.log(await check(tampered));
})();
