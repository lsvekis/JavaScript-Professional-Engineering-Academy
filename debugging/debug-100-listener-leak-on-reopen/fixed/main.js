let likes = 0;
function openPanel() {
  const button = document.querySelector("#like");
  const controller = new AbortController();
  button.addEventListener("click", () => likes++, { signal: controller.signal });
  return { close() { controller.abort(); } };
}
for (let i = 0; i < 3; i++) { const panel = openPanel(); if (i < 2) panel.close(); }
document.querySelector("#like").click();
console.log("likes after one click: " + likes);
