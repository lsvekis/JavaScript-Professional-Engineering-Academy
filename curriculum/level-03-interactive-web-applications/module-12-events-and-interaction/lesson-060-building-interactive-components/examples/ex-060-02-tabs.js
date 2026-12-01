function createTabs(root) {
  const tabs = [...root.querySelectorAll('[role="tab"]')];
  const panels = [...root.querySelectorAll('[role="tabpanel"]')];
  let active = 0;
  function render() {
    tabs.forEach((tab, i) => tab.setAttribute("aria-selected", String(i === active)));
    panels.forEach((panel, i) => { panel.hidden = i !== active; });
  }
  root.addEventListener("click", (event) => {
    const tab = event.target.closest('[role="tab"]');
    if (!tab) return;
    active = tabs.indexOf(tab);
    render();
  });
  render();
  return { get active() { return active; } };
}
const tabs = createTabs(document.querySelector(".tabs"));
document.querySelectorAll('[role="tab"]')[1].click();
console.log(tabs.active, [...document.querySelectorAll('[role="tabpanel"]')].map((p) => p.hidden).join(" "));
