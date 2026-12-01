localStorage.setItem("count", "1");
let count = Number(localStorage.getItem("count"));
count = count + 1;
localStorage.setItem("count", count);
console.log(localStorage.getItem("count"));
