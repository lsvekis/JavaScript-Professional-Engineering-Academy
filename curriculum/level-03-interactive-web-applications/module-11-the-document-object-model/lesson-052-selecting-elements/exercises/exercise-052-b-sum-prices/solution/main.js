let sum = 0;
document.querySelectorAll(".price").forEach((el) => {
  sum += Number(el.textContent);
});
console.log(`Sum: ${sum}`);
