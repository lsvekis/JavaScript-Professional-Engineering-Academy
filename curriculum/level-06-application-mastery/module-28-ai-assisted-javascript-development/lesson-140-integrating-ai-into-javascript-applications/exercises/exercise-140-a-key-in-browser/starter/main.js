const pageScript = `
  const AI_KEY = "sk_live_51Hx9example";
  fetch("https://ai.example.com/v1/chat", { headers: { Authorization: "Bearer " + AI_KEY } });
`;
// Anyone can open DevTools > Sources and search the page's scripts:
const found = pageScript.match(/sk_\w+/);
console.log(found ? "key visible to every visitor: " + found[0] : "no key in the page");
