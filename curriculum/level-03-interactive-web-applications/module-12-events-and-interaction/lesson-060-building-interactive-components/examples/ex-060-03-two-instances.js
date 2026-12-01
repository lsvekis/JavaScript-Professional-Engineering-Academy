function createCounter(root) {
  let count = 0;
  const output = root.querySelector("output");
  root.querySelector("button").addEventListener("click", () => {
    count++;
    output.textContent = count;
  });
}
document.querySelectorAll(".counter").forEach(createCounter);
const [a, c] = document.querySelectorAll(".counter button");
a.click(); a.click(); c.click();
console.log([...document.querySelectorAll("output")].map((o) => o.textContent).join(" / "));
