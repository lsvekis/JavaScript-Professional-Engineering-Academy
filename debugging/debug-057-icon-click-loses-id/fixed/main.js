let deleted = null;
const button = document.querySelector(".delete");
button.addEventListener("click", (event) => {
  deleted = event.currentTarget.dataset.id;
  console.log("Deleting " + deleted);
});
document.querySelector(".icon").click();
