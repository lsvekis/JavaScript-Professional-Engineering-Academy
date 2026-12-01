const bio = document.querySelector("#bio");
const left = document.querySelector("#left");
bio.addEventListener("input", () => {
  left.textContent = (40 - bio.value.length) + " left";
});
bio.value = "Hello";
bio.dispatchEvent(new Event("input"));
console.log(left.textContent);
