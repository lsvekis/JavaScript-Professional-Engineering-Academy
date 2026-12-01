// app.js · connects the page to the logic file. Provided complete: you will write code like this in Level 3.

const DEFAULT_PANTRY = ["egg", "cheese", "bread", "garlic", "rice"];
const $ = (id) => document.querySelector("#" + id);
const servings = {};

for (const item of allIngredients(RECIPES)) {
  const label = document.createElement("label");
  label.innerHTML = "<input type=\"checkbox\"> <span></span>";
  label.querySelector("input").value = item;
  label.querySelector("input").checked = DEFAULT_PANTRY.includes(item);
  label.querySelector("span").textContent = item;
  $("pantry").append(label);
}

const pantry = () => [...document.querySelectorAll("#pantry input:checked")].map((i) => i.value);

function render() {
  const p = pantry();
  const can = makeable(RECIPES, p);
  $("can-make").textContent = can.length ? "You can make: " + can.join(", ") : "Nothing can be made with this pantry.";
  $("recipes").innerHTML = "";
  for (const r0 of RECIPES) {
    const r = scaleRecipe(r0, servings[r0.id] ?? r0.servings);
    const missing = missingFor(r, p);
    const li = document.createElement("li");
    li.innerHTML = "<label><input type=\"checkbox\" data-pick> <strong></strong></label> · <span class=\"small\"></span> <label class=\"small\">Servings <input type=\"number\" min=\"1\" max=\"12\" style=\"width:60px\" data-servings></label><div class=\"small muted\"></div><div class=\"small missing\"></div>";
    li.dataset.id = r.id;
    li.querySelector("strong").textContent = r.name;
    li.querySelector("span.small").textContent = r.minutes + " min";
    li.querySelector("[data-servings]").value = r.servings;
    li.querySelector("[data-pick]").checked = !!servings["pick-" + r.id];
    li.querySelector(".muted").textContent = r.ingredients.map((i) => i.qty + " " + i.unit + " " + i.item).join(", ");
    li.querySelector(".missing").textContent = missing.length ? "Missing: " + missing.join(", ") : "Ready to cook";
    $("recipes").append(li);
  }
  renderShopping();
}

function renderShopping() {
  const picked = RECIPES.filter((r) => servings["pick-" + r.id]).map((r) => scaleRecipe(r, servings[r.id] ?? r.servings));
  const list = shoppingList(picked, pantry());
  $("shopping").innerHTML = list.length ? "" : "<li>Tick recipes to build a list.</li>";
  for (const l of list) { const li = document.createElement("li"); li.textContent = l.qty + " " + l.unit + " " + l.item; $("shopping").append(li); }
}

$("pantry").addEventListener("change", render);
$("recipes").addEventListener("change", (event) => {
  const id = event.target.closest("li").dataset.id;
  if (event.target.matches("[data-pick]")) servings["pick-" + id] = event.target.checked;
  if (event.target.matches("[data-servings]")) servings[id] = Math.max(1, Number(event.target.value) || 1);
  render();
});
render();
