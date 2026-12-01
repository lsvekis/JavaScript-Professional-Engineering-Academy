// app.js · connects the page to the logic file. Provided complete: you will write code like this in Level 3.

let index = 0, score = 0, streak = 0, best = 0, answered = false;
const $ = (id) => document.querySelector("#" + id);

function renderQuestion() {
  const q = QUESTIONS[index];
  answered = false;
  $("progress").textContent = progressText(index, QUESTIONS.length);
  $("question").textContent = q.text;
  $("options").innerHTML = "";
  q.options.forEach((text, i) => {
    const b = document.createElement("button");
    b.type = "button"; b.textContent = text; b.dataset.choice = i;
    $("options").append(b);
  });
  $("feedback").textContent = ""; $("next").hidden = true;
  $("question-box").hidden = false; $("results").hidden = true; $("restart").hidden = true;
}

$("options").addEventListener("click", (event) => {
  const b = event.target.closest("button");
  if (!b || answered) return;
  answered = true;
  const q = QUESTIONS[index], choice = Number(b.dataset.choice);
  const correct = isCorrect(choice, q.answer);
  score += pointsFor(correct, streak);
  streak = streakAfter(streak, correct);
  best = bestStreak(best, streak);
  b.classList.add(correct ? "right" : "wrong");
  $("options").children[q.answer].classList.add("right");
  $("feedback").textContent = correct ? "Correct!" : "Not quite. The answer is " + q.options[q.answer] + ".";
  $("score").textContent = score; $("streak").textContent = streak; $("best").textContent = best;
  $("next").textContent = nextIndex(index, QUESTIONS.length) === -1 ? "See results" : "Next question";
  $("next").hidden = false; $("next").focus();
});

$("next").addEventListener("click", () => {
  const n = nextIndex(index, QUESTIONS.length);
  if (n !== -1) { index = n; renderQuestion(); return; }
  const percent = percentScore(score, maxScore(QUESTIONS.length));
  $("question-box").hidden = true; $("next").hidden = true; $("results").hidden = false; $("restart").hidden = false;
  $("final").textContent = score + " points (" + percent + "%)";
  $("message").textContent = resultMessage(percent);
});

$("restart").addEventListener("click", () => {
  index = 0; score = 0; streak = 0;
  $("score").textContent = 0; $("streak").textContent = 0;
  renderQuestion();
});

renderQuestion();
