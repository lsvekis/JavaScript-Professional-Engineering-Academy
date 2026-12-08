const pageScript = `
  fetch("/api/chat", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ text: "Hello" }) });
`;
// Anyone can open DevTools > Sources and search the page's scripts:
const found = pageScript.match(/sk_\w+/);
console.log(found ? "key visible to every visitor: " + found[0] : "no key in the page");
