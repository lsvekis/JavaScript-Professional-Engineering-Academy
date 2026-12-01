// app.js · connects the page to the logic file. Provided complete: you will write code like this in Level 3.

const form = document.querySelector("#grade-form");
const $ = (id) => document.querySelector("#" + id);

form.addEventListener("submit", (event) => {
  event.preventDefault();
  let points = 0, weightDone = 0, error = "";
  const percents = [];
  for (const i of [1, 2]) {
    const max = Number($("m" + i).value), weight = Number($("w" + i).value);
    const r = parseScore($("s" + i).value, max);
    $("s" + i).setAttribute("aria-invalid", String(!r.ok));
    if (!r.ok) { error = error || "Row " + i + ": " + r.error; continue; }
    const p = percentage(r.value, max);
    percents.push(p + "%");
    points += weightedPoints(p, weight);
    weightDone += weight;
  }
  $("form-error").textContent = error;
  if (error) return;
  const soFar = courseSoFar(points, weightDone);
  const letter = letterGrade(soFar);
  $("percents").textContent = percents.join(" · ");
  $("so-far").textContent = soFar + "% over " + weightDone + "% of the course" + (isPassing(soFar) ? "" : " (not passing yet)");
  $("letter").textContent = letter + " (" + gradePoints(letter) + ")";
  const needed = neededOnRemaining(points, weightDone, Number($("target").value));
  $("needed").textContent = needed === -1 ? "Not possible" : needed === 0 ? "Target already reached" : needed + "%";
});
