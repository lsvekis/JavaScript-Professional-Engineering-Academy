let opened = null;
document.querySelector("#inbox").addEventListener("click", (event) => {
  opened = event.target.dataset.id;
});
document.querySelectorAll(".badge")[1].click();
console.log("Opened:", opened);
