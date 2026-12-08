const reviews = [{ user: "Ada", stars: 5, text: "Great <b>lamp</b>!" }, { user: "<script>Eve</script>", stars: 1, text: "\"><img src=x onerror=alert(1)>" }];
const tbody = document.querySelector("#rows");
for (const r of reviews) {
  const tr = document.createElement("tr");
  for (const value of [r.user, "★".repeat(r.stars), r.text]) { const td = document.createElement("td"); td.textContent = value; tr.append(td); }
  tbody.append(tr);
}
console.log("rows:", tbody.rows.length, "| elements inside cells:", tbody.querySelectorAll("td *").length);
console.log(tbody.rows[1].cells[0].textContent);
