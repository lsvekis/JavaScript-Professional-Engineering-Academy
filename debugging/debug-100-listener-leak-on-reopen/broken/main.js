let likes = 0;
function openPanel() {
  const button = document.querySelector("#like");
  button.addEventListener("click", () => likes++);
  return { close() {} };
}
for (let i = 0; i < 3; i++) { const panel = openPanel(); if (i < 2) panel.close(); }
document.querySelector("#like").click();
console.log("likes after one click: " + likes);
