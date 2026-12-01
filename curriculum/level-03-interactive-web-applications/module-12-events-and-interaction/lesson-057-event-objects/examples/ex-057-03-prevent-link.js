const link = document.querySelector("#delete");
link.addEventListener("click", (event) => {
  event.preventDefault();
  console.log("Ask before deleting", link.getAttribute("href"));
});
const ev = new MouseEvent("click", { cancelable: true });
const notCancelled = link.dispatchEvent(ev);
console.log(notCancelled, ev.defaultPrevented);
