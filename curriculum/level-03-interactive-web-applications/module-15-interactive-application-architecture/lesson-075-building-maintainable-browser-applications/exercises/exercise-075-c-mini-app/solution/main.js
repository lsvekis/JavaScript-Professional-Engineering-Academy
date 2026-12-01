function startApp(root, storage) {
  const config = { key: "habits:v1" };
  const defaults = [{ id: 1, name: "Walk", done: false }, { id: 2, name: "Read", done: false }, { id: 3, name: "Water", done: false }];
  const logic = {
    toggle: (habits, id) => habits.map((h) => (h.id === id ? { ...h, done: !h.done } : h)),
    progress: (habits) => habits.filter((h) => h.done).length + "/" + habits.length + " done"
  };
  const persistence = {
    load() { try { return JSON.parse(storage.getItem(config.key)) ?? defaults; } catch { return defaults; } },
    save(habits) { try { storage.setItem(config.key, JSON.stringify(habits)); } catch {} }
  };
  let habits = persistence.load();
  function render() {
    const ul = document.createElement("ul");
    ul.append(...habits.map((h) => {
      const li = document.createElement("li");
      const b = document.createElement("button");
      b.type = "button";
      b.dataset.id = h.id;
      b.textContent = (h.done ? "✓ " : "○ ") + h.name;
      b.setAttribute("aria-pressed", String(h.done));
      li.append(b);
      return li;
    }));
    const p = document.createElement("p");
    p.textContent = logic.progress(habits);
    root.replaceChildren(ul, p);
  }
  root.addEventListener("click", (event) => {
    const b = event.target.closest("button[data-id]");
    if (!b) return;
    habits = logic.toggle(habits, Number(b.dataset.id));
    persistence.save(habits);
    render();
  });
  render();
}
const root = document.querySelector("#app");
startApp(root, localStorage);
const click = (name) => [...root.querySelectorAll("button")].find((b) => b.textContent.endsWith(name)).click();
click("Walk");
click("Water");
console.log(root.querySelector("p").textContent, JSON.parse(localStorage.getItem("habits:v1")).length);
