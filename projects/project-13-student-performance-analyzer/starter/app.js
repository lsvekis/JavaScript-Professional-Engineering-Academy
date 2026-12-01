// app.js · connects the page to the logic file. Provided complete: you will write code like this in Level 3.

const $ = (id) => document.querySelector("#" + id);

function render() {
  const summaries = studentSummaries(STUDENTS);
  $("ranking").innerHTML = "";
  rankStudents(summaries).forEach((s, i) => {
    const tr = document.createElement("tr");
    for (const v of [i + 1, s.name, s.average, s.letter]) { const td = document.createElement("td"); td.textContent = v; tr.append(td); }
    tr.children[2].className = "num";
    $("ranking").append(tr);
  });
  $("subjects").textContent = Object.entries(subjectAverages(STUDENTS)).map(([k, v]) => k + " " + v).join(" · ");
  $("distribution").textContent = Object.entries(gradeDistribution(summaries)).map(([k, v]) => k + ": " + v).join(" · ");
  renderSupport();
}

function renderSupport() {
  const list = needsSupport(STUDENTS, Number($("threshold").value));
  $("support").innerHTML = "";
  if (list.length === 0) { $("support").innerHTML = "<li>Nobody is below the threshold.</li>"; return; }
  for (const s of list) { const li = document.createElement("li"); li.textContent = s.name + " · " + s.average + " (weakest: " + s.weakest + ")"; $("support").append(li); }
}

$("threshold").addEventListener("input", renderSupport);
render();
