const count = document.querySelector("#count");
count.textContent = Number(count.textContent) + 1;
count.textContent = "three";
console.log(Number(count.textContent) + 1);
const state = { count: 2 };
state.count++;
count.textContent = state.count;
console.log(state.count + 1);
