const summary = document.querySelector("#summary");
function renderSummary(errors) {
  const list = summary.querySelector("ul");
  list.replaceChildren(...errors.map(({ id, message }) => {
    const li = document.createElement("li");
    const a = document.createElement("a");
    a.href = "#" + id;
    a.textContent = message;
    li.append(a);
    return li;
  }));
  summary.hidden = errors.length === 0;
  if (errors.length) summary.focus();
}
renderSummary([{ id: "u", message: "Enter a username" }, { id: "e", message: "Enter a valid email" }]);
console.log(summary.hidden, document.activeElement.id);
console.log([...summary.querySelectorAll("a")].map((a) => a.getAttribute("href")).join(" "));
