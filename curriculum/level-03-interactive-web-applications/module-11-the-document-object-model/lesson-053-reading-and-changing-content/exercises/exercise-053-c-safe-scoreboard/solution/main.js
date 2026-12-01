function renderScore(el, name, score) {
  el.textContent = `${name}: ${score} pts`;
  return el;
}
const board = document.querySelector("#board");
for (const [name, score] of [["Ada", 90], ["<b>Eve</b>", 75]]) {
  const li = document.createElement("li");
  board.append(li);
  console.log(renderScore(li, name, score).textContent);
}
