const tablist = document.querySelector('[role="tablist"]');
const tabs = [...tablist.children];
let active = 0;
function render() {
  tabs.forEach((t, i) => t.setAttribute("aria-selected", String(i === active)));
}
tablist.addEventListener("click", (event) => {
  const tab = event.target.closest('[role="tab"]');
  if (!tab) return;
  active = tabs.indexOf(tab);
  render();
});
tablist.children[1].click();
tablist.children[2].click();
const state = () => [...tablist.children].map((t) => t.textContent + ":" + t.getAttribute("aria-selected")).join(" ");
console.log(state());
