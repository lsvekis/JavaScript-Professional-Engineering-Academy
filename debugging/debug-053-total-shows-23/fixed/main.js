const a = document.querySelector("#a");
const b = document.querySelector("#b");
const sum = document.querySelector("#sum");
sum.textContent = "Sum: " + (Number(a.value) + Number(b.value));
console.log(sum.textContent);
