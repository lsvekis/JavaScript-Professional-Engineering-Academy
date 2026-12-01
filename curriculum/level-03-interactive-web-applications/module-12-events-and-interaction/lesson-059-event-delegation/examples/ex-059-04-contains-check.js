const inner = document.querySelector("#inner");
inner.addEventListener("click", (event) => {
  const row = event.target.closest(".row");
  console.log(row ? row.id : null, inner.contains(row));
  const safe = row && inner.contains(row) ? row : null;
  console.log("safe:", safe);
});
inner.querySelector(".x").click();
