const filter = document.querySelector("#filter");
const items = [...document.querySelectorAll("#fruits li")];
filter.addEventListener("input", () => {
  const q = filter.value.trim().toLowerCase();
  for (const li of items) li.hidden = !li.textContent.toLowerCase().includes(q);
});
filter.value = "ap";
filter.dispatchEvent(new Event("input"));
console.log(items.filter((li) => !li.hidden).map((li) => li.textContent).join(", "));
