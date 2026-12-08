const rules = [
  ["api", ["fetch", "request", "server", "endpoint"]],
  ["ui", ["dom", "render", "click", "element", "html"]],
  ["state", ["store", "subscribe", "current state"]]
];
function layerFor(description) {
  const text = description.toLowerCase();
  const match = rules.find(([, words]) => words.some((w) => text.includes(w)));
  return match ? match[0] : "logic";
}
const jobs = ["Fetch products from the server", "Render the cart as HTML", "Calculate tax and discounts", "Store the current state and notify subscribers"];
for (const j of jobs) console.log(layerFor(j) + ": " + j);
