const students = [{ name: "Ana", score: 91 }, { name: "Ben", score: 68 }, { name: "Cy", score: 79 }];
function grade(score) {
  if (score >= 90) return "A";
  if (score >= 75) return "B";
  return "C";
}
function render(list) {
  document.querySelector("#report").replaceChildren(...list.map((s) => {
    const li = document.createElement("li");
    li.textContent = s.name + ": " + grade(s.score);
    return li;
  }));
}
render(students);
console.log(document.querySelector("#report").textContent);
