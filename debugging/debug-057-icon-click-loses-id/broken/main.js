let deleted = null;
const button = document.querySelector(".delete");
button.addEventListener("click", (event) => {
  deleted = event.target.dataset.id;
  console.log("Deleting " + deleted);
});
document.querySelector(".icon").click();
