// app.js · connects the models to accessible markup: a switch, tabs and an accordion, mounted from data-component attributes. You write this file.

const bus = new Emitter();
// Adds a line to the event log.
function log(text) {
  document.querySelector("#log").append(Object.assign(document.createElement("li"), { textContent: text }));
}

// A toggle switch.
function mountSwitch(el) {
  bus.on("log", log);
  el.addEventListener("click", () => {
    const on = el.getAttribute("aria-checked") !== "true";
    el.setAttribute("aria-checked", String(on));
    bus.emit("log", el.textContent + (on ? " on" : " off"));
  });
}

// Accessible tabs driven by a TabsModel.
function mountTabs(root, n) {
  const tabs = [...root.querySelectorAll("[role=tab]")];
  const panels = [...root.querySelectorAll("[role=tabpanel]")];
  const model = new TabsModel(tabs.length);
  tabs.forEach((tab, i) => {
    tab.id = "tab-" + n + "-" + i;
    panels[i].id = "panel-" + n + "-" + i;
    tab.setAttribute("aria-controls", panels[i].id);
    panels[i].setAttribute("aria-labelledby", tab.id);
    tab.addEventListener("click", () => model.select(i));
  });
  const render = () => {
    tabs.forEach((tab, i) => {
      tab.setAttribute("aria-selected", String(i === model.index));
      tab.tabIndex = i === model.index ? 0 : -1;
      panels[i].hidden = i !== model.index;
    });
  };
  model.on("change", ({ index }) => {
    render();
    tabs[index].focus();
    bus.emit("log", "Tab: " + tabs[index].textContent);
  });
  root.querySelector("[role=tablist]").addEventListener("keydown", (event) => {
    const action = { ArrowRight: "next", ArrowLeft: "prev", Home: "first", End: "last" }[event.key];
    if (!action) return;
    event.preventDefault();
    model[action]();
  });
  render();
  return model;
}

// An accordion driven by a DisclosureGroup.
function mountAccordion(root, n) {
  const buttons = [...root.querySelectorAll("h2 > button")];
  const panels = buttons.map((b) => b.parentElement.nextElementSibling);
  const model = new DisclosureGroup(buttons.length, { multiple: root.dataset.multiple === "true" });
  buttons.forEach((b, i) => {
    panels[i].id = "acc-" + n + "-" + i;
    b.setAttribute("aria-controls", panels[i].id);
    b.setAttribute("aria-expanded", "false");
    panels[i].hidden = true;
    b.addEventListener("click", () => model.toggle(i));
  });
  model.on("toggle", ({ index, open }) => {
    buttons[index].setAttribute("aria-expanded", String(open));
    panels[index].hidden = !open;
    bus.emit("log", (open ? "Open: " : "Closed: ") + buttons[index].textContent);
  });
  return model;
}

// Mounts every [data-component] element. Returns the created models by name.
const MOUNTERS = { switch: mountSwitch, tabs: mountTabs, accordion: mountAccordion };
const mounted = {};
document.querySelectorAll("[data-component]").forEach((el, n) => {
  mounted[el.dataset.component] = MOUNTERS[el.dataset.component](el, n);
});
