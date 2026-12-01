const tablist = document.querySelector('[role="tablist"]');
let previous = tablist.children[0];
tablist.addEventListener("click", (event) => {
  const tab = event.target.closest('[role="tab"]');
  if (!tab) return;
  tab.setAttribute("aria-selected", "true");
  tablist.children[0].setAttribute("aria-selected", "false");
  previous = tab;
});
tablist.children[1].click();
tablist.children[2].click();
const state = () => [...tablist.children].map((t) => t.textContent + ":" + t.getAttribute("aria-selected")).join(" ");
console.log(state());
