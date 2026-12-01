// app.js · connects the page to the logic file. Provided complete: you will write code like this in Level 3.

const $ = (id) => document.querySelector("#" + id);
const money = (n) => "$" + n.toFixed(2);
$("csv").value = SALES_CSV;

function run() {
  const { rows, errors } = parseCsv($("csv").value);
  const key = $("group").value;
  $("summary").textContent = rows.length + " rows · " + money(totalRevenue(rows)) + " revenue · " + uniqueValues(rows, "rep").length + " reps" + (errors.length ? " · could not read line " + errors.join(", ") : "");
  $("group-head").textContent = $("group").selectedOptions[0].textContent;
  $("groups").innerHTML = "";
  for (const { key: k, total } of ranked(sumBy(rows, key))) {
    const tr = document.createElement("tr"); tr.innerHTML = "<td></td><td class=\"num\"></td>";
    tr.children[0].textContent = k; tr.children[1].textContent = money(total); $("groups").append(tr);
  }
  $("months").innerHTML = "";
  for (const m of growth(monthlyRevenue(rows))) {
    const tr = document.createElement("tr"); tr.innerHTML = "<td></td><td class=\"num\"></td><td class=\"num\"></td>";
    tr.children[0].textContent = m.month; tr.children[1].textContent = money(m.total);
    tr.children[2].textContent = m.change === null ? "–" : (m.change > 0 ? "+" : "") + m.change + "%";
    $("months").append(tr);
  }
}
$("run").addEventListener("click", run);
$("group").addEventListener("change", run);
run();
