let opened = null;
document.querySelector("#inbox").addEventListener("click", (event) => {
  const item = event.target.closest("li");
  if (item) opened = item.dataset.id;
});
document.querySelectorAll(".badge")[1].click();
console.log("Opened:", opened);
