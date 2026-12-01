for (const id of ["page", "card", "like"]) {
  document.getElementById(id).addEventListener("click", () => console.log(id));
}
document.getElementById("like").click();
