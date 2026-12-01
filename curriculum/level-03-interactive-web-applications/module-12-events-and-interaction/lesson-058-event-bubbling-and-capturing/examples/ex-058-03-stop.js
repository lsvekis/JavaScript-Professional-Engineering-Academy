let open = true;
document.getElementById("backdrop").addEventListener("click", () => {
  open = false;
  console.log("backdrop: close dialog");
});
document.getElementById("dialog").addEventListener("click", (e) => {
  e.stopPropagation();
  console.log("dialog: keep open");
});
document.getElementById("ok").click();
console.log("open:", open);
document.getElementById("backdrop").click();
console.log("open:", open);
