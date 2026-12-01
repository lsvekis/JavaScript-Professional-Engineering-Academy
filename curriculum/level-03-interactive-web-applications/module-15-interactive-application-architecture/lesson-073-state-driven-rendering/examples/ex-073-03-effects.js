const reducer = (s, a) => (a.type === "setTheme" ? { ...s, theme: a.theme } : s);
let state = { theme: localStorage.getItem("theme") ?? "light" };
const subs = [
  (s) => { document.querySelector("#theme").textContent = "Theme: " + s.theme; },
  (s) => localStorage.setItem("theme", s.theme)
];
const dispatch = (a) => { state = reducer(state, a); subs.forEach((f) => f(state)); };
dispatch({ type: "setTheme", theme: "dark" });
console.log(document.querySelector("#theme").textContent, localStorage.getItem("theme"));
