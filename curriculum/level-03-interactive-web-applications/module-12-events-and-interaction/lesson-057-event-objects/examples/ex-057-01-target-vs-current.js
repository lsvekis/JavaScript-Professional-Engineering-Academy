const card = document.querySelector("#card");
card.addEventListener("click", (event) => {
  console.log("target:", event.target.tagName, "current:", event.currentTarget.id);
});
document.querySelector("#buy").click();
card.click();
