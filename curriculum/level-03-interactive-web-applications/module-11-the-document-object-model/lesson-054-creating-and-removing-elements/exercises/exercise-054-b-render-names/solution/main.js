const names = ["Ada", "Grace", "Linus"];
const team = document.querySelector("#team");
for (const name of names) {
  const li = document.createElement("li");
  li.textContent = name;
  team.append(li);
}
