// app.js · connects the page to the logic file. Provided complete: you will write code like this in Level 3.

const $ = (id) => document.querySelector("#" + id);

function render() {
  $("headline").textContent = RESPONSES.length + " responses · satisfaction " + averageOf(RESPONSES, "satisfaction") + " / 5 · NPS " + nps(RESPONSES);
  const counts = ratingCounts(RESPONSES), max = Math.max(1, ...counts);
  $("ratings").innerHTML = "";
  counts.forEach((n, i) => {
    const li = document.createElement("li");
    li.innerHTML = "<span></span><span class=\"bar\"></span><span></span>";
    li.children[0].textContent = (i + 1) + "★"; li.children[1].style.width = (n / max * 200) + "px"; li.children[2].textContent = n;
    $("ratings").append(li);
  });
  $("features").textContent = featureRanking(RESPONSES).map((f) => f.feature + " " + f.count).join(" · ");
  $("words").textContent = topWords(RESPONSES, STOPWORDS, 4).map((w) => w.word + " " + w.count).join(" · ");
  renderTeams();
}
function renderTeams() {
  $("teams").textContent = Object.entries(byTeam(RESPONSES, $("measure").value)).map(([t, v]) => t + " " + v).join(" · ");
}
$("measure").addEventListener("change", renderTeams);
render();
