const names = ["Ada", "Alan", "Grace", "Linus", "Margaret", "Barbara", "Ken", "Dennis", "Anita", "Radia"];
const SIZE = 3;
const state = { q: "", page: 1 };
const $ = (s) => document.querySelector(s);
function render() {
  const q = state.q.trim().toLowerCase();
  const found = names.filter((n) => n.toLowerCase().includes(q));
  const pages = Math.max(1, Math.ceil(found.length / SIZE));
  state.page = Math.min(Math.max(1, state.page), pages);
  const shown = found.slice((state.page - 1) * SIZE, state.page * SIZE);
  $("#list").replaceChildren(...shown.map((n) => Object.assign(document.createElement("li"), { textContent: n })));
  $("#status").textContent = `Page ${state.page} of ${pages} (${found.length} results)`;
  $("#prev").disabled = state.page === 1;
  $("#next").disabled = state.page === pages;
}
$("#q").addEventListener("input", () => { state.q = $("#q").value; state.page = 1; render(); });
$("#prev").addEventListener("click", () => { state.page--; render(); });
$("#next").addEventListener("click", () => { state.page++; render(); });
render();
$("#next").click();
$("#next").click();
$("#q").value = "a";
$("#q").dispatchEvent(new Event("input"));
$("#next").click();
console.log($("#status").textContent);
