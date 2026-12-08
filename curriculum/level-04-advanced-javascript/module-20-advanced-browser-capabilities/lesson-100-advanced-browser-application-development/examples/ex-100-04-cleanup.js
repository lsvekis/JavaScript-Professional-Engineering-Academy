function openView() {
  const controller = new AbortController();
  const { signal } = controller;
  let clicks = 0;
  document.querySelector("#b").addEventListener("click", () => clicks++, { signal });
  window.addEventListener("resize", () => {}, { signal });
  const load = fetch("https://api.example.com/slow?ms=500", { signal }).then(() => "loaded", (e) => e.name);
  return { close: () => controller.abort(), clicks: () => clicks, load };
}
const view = openView();
const button = document.querySelector("#b");
button.click(); button.click();
view.close();
button.click();
console.log("clicks counted:", view.clicks());
console.log("request:", await view.load);
