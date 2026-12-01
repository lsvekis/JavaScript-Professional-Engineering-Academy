const button = document.querySelector("#add");
const output = document.querySelector("#count");
let count = 0;
button.addEventListener("click", () => {
  count++;
  output.textContent = count;
});
button.click();
button.click();
button.click();
console.log(output.textContent);
