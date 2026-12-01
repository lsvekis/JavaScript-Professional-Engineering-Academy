const cities = ["Toronto", "Tokyo", "Lima", "Tallinn", "Oslo"];
const state = { q: "" };
function render() {
  const q = state.q.trim().toLowerCase();
  const matches = cities.filter((c) => c.toLowerCase().includes(q));
  document.querySelector("#count").textContent = matches.length ? matches.length + " results" : "No results";
  document.querySelector("#results").replaceChildren(...matches.map((c) => Object.assign(document.createElement("li"), { textContent: c })));
}
const input = document.querySelector("#q");
input.addEventListener("input", () => { state.q = input.value; render(); });
render();
for (const text of ["to", "xyz"]) {
  input.value = text;
  input.dispatchEvent(new Event("input"));
  console.log(document.querySelector("#count").textContent, document.querySelector("#results").textContent);
}
