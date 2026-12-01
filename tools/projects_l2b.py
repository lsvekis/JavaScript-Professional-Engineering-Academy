"""Level 2 projects 16–20 (20 is the Level 2 capstone)."""
from project_kit import sec, prompts
from projects_l2a import SCOPE, WIRING

def cells(*vals):
    return "".join("<td>%s</td>" % v for v in vals)

# ---------------------------------------------------------------- Project 16
P16 = dict(
 number=16, level=2, appTitle="Recipe and Ingredient Organizer", logicFile="recipes.js", dataFile="data.js",
 data='''
// data.js · fictional recipes for practice. Provided.
const RECIPES = [
  { id: "r1", name: "Tomato Pasta", servings: 2, minutes: 20, ingredients: [{ item: "pasta", qty: 200, unit: "g" }, { item: "tomato", qty: 3, unit: "pcs" }, { item: "garlic", qty: 2, unit: "cloves" }, { item: "olive oil", qty: 2, unit: "tbsp" }] },
  { id: "r2", name: "Veggie Omelette", servings: 1, minutes: 10, ingredients: [{ item: "egg", qty: 3, unit: "pcs" }, { item: "pepper", qty: 1, unit: "pcs" }, { item: "cheese", qty: 30, unit: "g" }] },
  { id: "r3", name: "Garlic Rice", servings: 2, minutes: 25, ingredients: [{ item: "rice", qty: 150, unit: "g" }, { item: "garlic", qty: 3, unit: "cloves" }, { item: "olive oil", qty: 1, unit: "tbsp" }] },
  { id: "r4", name: "Cheese Toast", servings: 1, minutes: 8, ingredients: [{ item: "bread", qty: 2, unit: "slices" }, { item: "cheese", qty: 40, unit: "g" }] },
  { id: "r5", name: "Pepper Stir-fry", servings: 2, minutes: 18, ingredients: [{ item: "rice", qty: 150, unit: "g" }, { item: "pepper", qty: 2, unit: "pcs" }, { item: "garlic", qty: 1, unit: "cloves" }, { item: "egg", qty: 1, unit: "pcs" }] },
];
''',
 logicIntro="recipe logic. Pure functions over nested arrays and objects.", appIntro=WIRING,
 summary="Find recipes you can cook with what is in the pantry, scale them to any number of servings and build a combined shopping list.",
 problem="A household keeps recipes with ingredient lists. They want to tick what is in the pantry and see what they can cook right now, scale a recipe for guests without changing the original, and get one shopping list for several recipes that adds up repeated ingredients.",
 scope=SCOPE,
 requirements=["List every ingredient once, sorted.", "Find recipes that use an ingredient, and quick recipes under a time limit.", "List the ingredients a recipe is missing from the pantry and the recipes that can be made now.", "Scale a recipe to a number of servings without changing the original (deep copy).", "Combine the missing ingredients of several recipes into one shopping list, adding quantities of the same item and unit."],
 userStories=["As a cook, I want to see what I can make with eggs, cheese, bread, garlic and rice.", "As a host, I want Tomato Pasta for 3 instead of 2.", "As a shopper, I want one list for the week's recipes."],
 acceptance=["With the default pantry, only Cheese Toast can be made.", "Tomato Pasta for 3 needs 300 g pasta and 4.5 tomatoes.", "The shopping list for Garlic Rice and Pepper Stir-fry is 1 tbsp olive oil and 2 pcs pepper."],
 layers=[{"name": "Data", "file": "data.js", "role": "Fictional recipes with nested ingredient lists. Provided."}, {"name": "Logic", "file": "recipes.js", "role": "Ingredient sets, searches, pantry checks, scaling and the shopping list. Your work."}, {"name": "Wiring", "file": "app.js", "role": "Pantry checkboxes, recipe cards and the shopping list. Provided."}],
 flow="Pantry checkboxes → pantry array → makeable / missingFor per recipe → cards; selected recipes → shoppingList; servings → scaleRecipe",
 html='''
<main class="app">
  <h1>Recipe and Ingredient Organizer</h1>
  <fieldset><legend>In my pantry</legend><div id="pantry" class="row"></div></fieldset>
  <p id="can-make" role="status"></p>
  <ul id="recipes" class="list"></ul>
  <h2>Shopping list for the ticked recipes</h2>
  <ul id="shopping" class="list" aria-live="polite"></ul>
</main>
''',
 css="fieldset { border: 1px solid #dde2ea; border-radius: 10px; }\n#recipes li { display: block; }\n.missing { color: #a05a00; }",
 logic=[
  sec(1, "collect every ingredient item in a Set, then return a sorted array", '''
// Every ingredient used by the recipes, once each, sorted.
function allIngredients(recipes) {
  const items = new Set();
  for (const r of recipes) for (const ing of r.ingredients) items.add(ing.item);
  return [...items].sort();
}
''', ret="[]"),
  sec(1, "recipes where some ingredient has this item", '''
// Recipes that use an ingredient.
function recipesWith(recipes, item) {
  return recipes.filter((r) => r.ingredients.some((ing) => ing.item === item));
}
''', ret="[]"),
  sec(1, "recipes that take at most maxMinutes", '''
// Recipes ready in maxMinutes or less.
function quickRecipes(recipes, maxMinutes) {
  return recipes.filter((r) => r.minutes <= maxMinutes);
}
''', ret="[]"),
  sec(2, "make a Set of the pantry; return the items of the recipe that are not in it", '''
// Ingredient items a recipe needs that are not in the pantry.
function missingFor(recipe, pantry) {
  const have = new Set(pantry);
  return recipe.ingredients.map((ing) => ing.item).filter((item) => !have.has(item));
}
''', ret="recipe.ingredients.map((ing) => ing.item)"),
  sec(2, "names of the recipes with nothing missing", '''
// Names of the recipes that can be made with the pantry.
function makeable(recipes, pantry) {
  return recipes.filter((r) => missingFor(r, pantry).length === 0).map((r) => r.name);
}
''', ret="[]"),
  sec(3, "factor = servings ÷ recipe.servings; return a NEW recipe with NEW ingredient objects, qty rounded to 2 decimals", '''
// A copy of the recipe for a different number of servings. The original is not changed.
function scaleRecipe(recipe, servings) {
  const factor = servings / recipe.servings;
  return { ...recipe, servings, ingredients: recipe.ingredients.map((ing) => ({ ...ing, qty: Math.round(ing.qty * factor * 100) / 100 })) };
}
''', ret="recipe"),
  sec(3, 'use a Map keyed by "item|unit" to add up the missing ingredients of every recipe; return [{ item, qty, unit }] sorted by item', '''
// One shopping list for several recipes: the missing ingredients, quantities added together.
function shoppingList(recipes, pantry) {
  const have = new Set(pantry);
  const totals = new Map();
  for (const r of recipes) {
    for (const { item, qty, unit } of r.ingredients) {
      if (have.has(item)) continue;
      const key = item + "|" + unit;
      totals.set(key, { item, unit, qty: (totals.get(key)?.qty ?? 0) + qty });
    }
  }
  return [...totals.values()].map(({ item, qty, unit }) => ({ item, qty, unit })).sort((a, b) => a.item.localeCompare(b.item));
}
''', ret="[]"),
 ],
 app=[sec(0, "", '''
const DEFAULT_PANTRY = ["egg", "cheese", "bread", "garlic", "rice"];
const $ = (id) => document.querySelector("#" + id);
const servings = {};

for (const item of allIngredients(RECIPES)) {
  const label = document.createElement("label");
  label.innerHTML = "<input type=\\"checkbox\\"> <span></span>";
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
    li.innerHTML = "<label><input type=\\"checkbox\\" data-pick> <strong></strong></label> · <span class=\\"small\\"></span> <label class=\\"small\\">Servings <input type=\\"number\\" min=\\"1\\" max=\\"12\\" style=\\"width:60px\\" data-servings></label><div class=\\"small muted\\"></div><div class=\\"small missing\\"></div>";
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
''')],
 tests=[
  dict(stage=1, name="Every ingredient once, sorted", kind="value", expr="allIngredients(RECIPES)", expect=["bread", "cheese", "egg", "garlic", "olive oil", "pasta", "pepper", "rice", "tomato"]),
  dict(stage=1, name="Recipes with garlic", kind="value", expr="recipesWith(RECIPES, 'garlic').map((r) => r.name)", expect=["Tomato Pasta", "Garlic Rice", "Pepper Stir-fry"]),
  dict(stage=1, name="Quick recipes", kind="value", expr="[quickRecipes(RECIPES, 15).map((r) => r.id), quickRecipes(RECIPES, 18).length]", expect=[["r2", "r4"], 3]),
  dict(stage=2, name="Missing ingredients", kind="value", expr="[missingFor(RECIPES[0], ['egg', 'cheese', 'bread', 'garlic', 'rice']), missingFor(RECIPES[3], ['bread', 'cheese'])]", expect=[["pasta", "tomato", "olive oil"], []]),
  dict(stage=2, name="Makeable recipes", kind="value", expr="[makeable(RECIPES, ['egg', 'cheese', 'bread', 'garlic', 'rice']), makeable(RECIPES, ['egg', 'cheese', 'bread', 'garlic', 'rice', 'pepper'])]", expect=[["Cheese Toast"], ["Veggie Omelette", "Cheese Toast", "Pepper Stir-fry"]]),
  dict(stage=2, name="An empty pantry makes nothing", kind="value", expr="makeable(RECIPES, [])", expect=[], hidden=True),
  dict(stage=3, name="Scaling for 3", kind="value", expr="scaleRecipe(RECIPES[0], 3).ingredients.map((i) => i.qty)", expect=[300, 4.5, 3, 3]),
  dict(stage=3, name="Scaling does not change the original (deep copy)", kind="value", expr="(scaleRecipe(RECIPES[0], 6), [RECIPES[0].servings, RECIPES[0].ingredients[0].qty])", expect=[2, 200]),
  dict(stage=3, name="Scaling rounds to 2 decimals", kind="value", expr="scaleRecipe(RECIPES[2], 3).ingredients[1].qty", expect=4.5),
  dict(stage=3, name="Shopping list for two recipes", kind="value", expr="shoppingList([RECIPES[2], RECIPES[4]], ['egg', 'cheese', 'bread', 'garlic', 'rice'])", expect=[{"item": "olive oil", "qty": 1, "unit": "tbsp"}, {"item": "pepper", "qty": 2, "unit": "pcs"}]),
  dict(stage=3, name="Repeated ingredients are added together", kind="value", expr="shoppingList([RECIPES[1], RECIPES[4]], ['egg'])", expect=[{"item": "cheese", "qty": 30, "unit": "g"}, {"item": "garlic", "qty": 1, "unit": "cloves"}, {"item": "pepper", "qty": 3, "unit": "pcs"}, {"item": "rice", "qty": 150, "unit": "g"}]),
 ],
 ui=[
  dict(stage=3, name="Acceptance: the default pantry makes Cheese Toast", kind="check", code="return document.querySelector('#can-make').textContent === 'You can make: Cheese Toast'", expectText="'You can make: Cheese Toast'"),
  dict(stage=3, name="Acceptance: ticking pepper adds two recipes", kind="check", code="const p = document.querySelector('#pantry input[value=\"pepper\"]'); p.checked = true; p.dispatchEvent(new Event('change', { bubbles: true })); const ok = document.querySelector('#can-make').textContent === 'You can make: Veggie Omelette, Cheese Toast, Pepper Stir-fry'; p.checked = false; p.dispatchEvent(new Event('change', { bubbles: true })); return ok", expectText="three recipes with pepper"),
  dict(stage=3, name="Acceptance: scaling a recipe card", kind="check", code="const s = document.querySelector('[data-id=\"r1\"] [data-servings]'); s.value = '3'; s.dispatchEvent(new Event('change', { bubbles: true })); return document.querySelector('[data-id=\"r1\"] .muted').textContent.startsWith('300 g pasta, 4.5 pcs tomato')", expectText="300 g pasta, 4.5 pcs tomato"),
  dict(stage=3, name="Acceptance: the shopping list for two ticked recipes", kind="check", code="for (const id of ['r3', 'r5']) { const c = document.querySelector('[data-id=\"' + id + '\"] [data-pick]'); c.checked = true; c.dispatchEvent(new Event('change', { bubbles: true })); } return [...document.querySelectorAll('#shopping li')].map((l) => l.textContent).join(' / ') === '1 tbsp olive oil / 2 pcs pepper'", expectText="1 tbsp olive oil / 2 pcs pepper"),
 ],
 stages=[
  dict(n=1, slug="ingredients", title="Ingredients and searches", lessons=["lesson-038", "lesson-045", "lesson-033"], goal="Work with the nested ingredient lists.", concepts=["nested arrays", "Set", "some", "filter"],
       steps=["Discover the problem: what can I cook tonight?", "Look at data.js: each recipe holds an array of ingredient objects.", "Implement allIngredients with a Set, recipesWith with some, and quickRecipes.", "Run the tests."]),
  dict(n=2, slug="pantry", title="Pantry checks", lessons=["lesson-045", "lesson-035", "lesson-032"], goal="Compare recipes with the pantry.", concepts=["Set.has", "map then filter", "pipelines"],
       steps=["Implement missingFor with a Set of pantry items.", "Implement makeable by reusing missingFor.", "Press Run App and tick pantry items."]),
  dict(n=3, slug="scale-and-shop", title="Scale and shop", lessons=["lesson-039", "lesson-042", "lesson-045"], goal="Scale recipes safely and build a combined shopping list.", concepts=["deep copies", "spread", "Map with composite keys", "optional chaining", "acceptance tests"],
       steps=["Implement scaleRecipe with new ingredient objects.", "Implement shoppingList with a Map keyed by item and unit.", "Run the logic and acceptance tests.", "Try an extension challenge."]),
 ],
 troubleshooting=[("Scaling a card changes the recipe permanently.", "A shallow copy shares the ingredient objects. Map them to new objects with { ...ing, qty }."), ("Pepper appears twice on the shopping list.", "Use one Map entry per item and unit and add the quantities."), ("'olive oil' is never in the pantry.", "Compare whole item names; the Set must contain 'olive oil' exactly.")],
 extensions=["Add tags (vegetarian, quick) and filter by them.", "Convert units on the shopping list (1000 g → 1 kg).", "Suggest the recipe that is missing the fewest ingredients."],
 prompts=prompts("Recipe and Ingredient Organizer", "explain the difference between a shallow and a deep copy using my scaleRecipe.", "check my shopping list for items that should be combined but are not.", "suggest the recipe missing the fewest ingredients."),
 sampleData={"pantry.json": ["egg", "cheese", "bread", "garlic", "rice"]},
 demo="for (const id of ['r3', 'r5']) { const c = document.querySelector('[data-id=\"' + id + '\"] [data-pick]'); c.checked = true; c.dispatchEvent(new Event('change', { bubbles: true })); }",
)

# ---------------------------------------------------------------- Project 17
P17 = dict(
 number=17, level=2, appTitle="Subscription Cost Analyzer", logicFile="subs.js", dataFile="data.js",
 data='''
// data.js · fictional subscriptions for practice. Provided.
const SUBSCRIPTIONS = [
  { name: "Streamly", price: 12.99, cycle: "monthly", category: "entertainment", lastUsedDays: 2 },
  { name: "TuneBox", price: 10.99, cycle: "monthly", category: "entertainment", lastUsedDays: 40 },
  { name: "CloudDrive", price: 99.99, cycle: "yearly", category: "productivity", lastUsedDays: 1 },
  { name: "NewsDaily", price: 2.5, cycle: "weekly", category: "news", lastUsedDays: 75 },
  { name: "FitTrack", price: 59.88, cycle: "yearly", category: "health", lastUsedDays: 120 },
  { name: "CodeLab", price: 19, cycle: "monthly", category: "productivity", lastUsedDays: 5 },
];
''',
 logicIntro="subscription logic. Pure functions that compare costs on a monthly basis.", appIntro=WIRING,
 summary="Compare subscriptions billed weekly, monthly and yearly on one monthly basis, find the expensive and unused ones and see what cancelling would save.",
 problem="Subscriptions are billed on different cycles, so it is hard to see what they really cost. A user wants every subscription converted to a monthly cost, totals per category, the most expensive ones, the ones not used for a month or more, and the yearly saving if they cancel those.",
 scope=SCOPE,
 requirements=["Convert weekly (× 52 ÷ 12), monthly and yearly (÷ 12) prices to a monthly cost, rounded to cents.", "Total the monthly and yearly cost.", "Total monthly cost per category.", "List the N most expensive subscriptions.", "List subscriptions not used for more than a number of days.", "Calculate the monthly and yearly saving for a set of cancelled names.", "Validate a new subscription (name, positive price, known cycle)."],
 userStories=["As a subscriber, I want to know what I really spend each month.", "As a subscriber, I want to see what I have not used in 30 days.", "As a subscriber, I want to know how much cancelling those would save in a year."],
 acceptance=["The total is $67.13 a month ($805.56 a year).", "Unused for more than 30 days: TuneBox, NewsDaily, FitTrack.", "Cancelling those saves $26.81 a month and $321.72 a year."],
 layers=[{"name": "Data", "file": "data.js", "role": "Fictional subscriptions. Provided."}, {"name": "Logic", "file": "subs.js", "role": "Monthly costs, totals, ranking, unused list, savings and validation. Your work."}, {"name": "Wiring", "file": "app.js", "role": "Table with cancel checkboxes, threshold and add form. Provided."}],
 flow="SUBSCRIPTIONS → monthlyCost each → totalMonthly / byCategory / mostExpensive; threshold → unused; ticked names (Set) → savings",
 html='''
<main class="app">
  <h1>Subscription Cost Analyzer</h1>
  <table><thead><tr><th>Cancel?</th><th>Name</th><th>Billed</th><th class="num">Per month</th><th class="num">Last used</th></tr></thead><tbody id="rows"></tbody></table>
  <p>Total: <strong id="total">–</strong></p>
  <p id="categories" class="small muted"></p>
  <p id="top" class="small"></p>
  <div class="row"><div class="field"><label for="days">Not used for more than (days)</label><input id="days" type="number" value="30" style="width:80px"></div><button type="button" id="tick-unused" class="secondary">Tick unused</button></div>
  <p id="unused"></p>
  <p class="big" id="savings" role="status">–</p>
  <h2>Add a subscription</h2>
  <form id="add-form" class="row" novalidate>
    <div class="field"><label for="name">Name</label><input id="name"></div>
    <div class="field"><label for="price">Price</label><input id="price" style="width:80px"></div>
    <div class="field"><label for="cycle">Billed</label><select id="cycle"><option>monthly</option><option>yearly</option><option>weekly</option></select></div>
    <button type="submit">Add</button>
  </form>
  <p id="add-error" class="error" aria-live="polite"></p>
</main>
''',
 css=".big { font-size: 1.2rem; font-weight: 700; }",
 logic=[
  sec(1, "weekly: price × 52 ÷ 12; monthly: price; yearly: price ÷ 12; round to cents", '''
// The cost of one subscription per month.
function monthlyCost({ price, cycle }) {
  const perMonth = cycle === "weekly" ? price * 52 / 12 : cycle === "yearly" ? price / 12 : price;
  return Math.round(perMonth * 100) / 100;
}
''', ret="0"),
  sec(1, "add the monthly costs with reduce and round", '''
// Total monthly cost.
function totalMonthly(subs) {
  return Math.round(subs.reduce((sum, s) => sum + monthlyCost(s), 0) * 100) / 100;
}
''', ret="0"),
  sec(1, "totalMonthly × 12, rounded", '''
// Total yearly cost.
function totalYearly(subs) {
  return Math.round(totalMonthly(subs) * 12 * 100) / 100;
}
''', ret="0"),
  sec(2, "reduce into { category: monthly total } rounded to cents", '''
// Monthly cost per category.
function byCategory(subs) {
  const totals = {};
  for (const s of subs) totals[s.category] = Math.round(((totals[s.category] ?? 0) + monthlyCost(s)) * 100) / 100;
  return totals;
}
''', ret="{}"),
  sec(2, "sort a copy by monthly cost (highest first) and return the first n names", '''
// Names of the n most expensive subscriptions per month.
function mostExpensive(subs, n) {
  return [...subs].sort((a, b) => monthlyCost(b) - monthlyCost(a)).slice(0, n).map((s) => s.name);
}
''', ret="[]"),
  sec(3, "names of subscriptions whose lastUsedDays is more than days", '''
// Names of subscriptions not used for more than a number of days.
function unused(subs, days) {
  return subs.filter((s) => s.lastUsedDays > days).map((s) => s.name);
}
''', ret="[]"),
  sec(3, "keep the subscriptions whose name is in the cancelled Set; return { monthly, yearly }", '''
// What cancelling some subscriptions saves. cancelled is a Set of names.
function savings(subs, cancelled) {
  const gone = subs.filter((s) => cancelled.has(s.name));
  return { monthly: totalMonthly(gone), yearly: totalYearly(gone) };
}
''', ret="{ monthly: 0, yearly: 0 }"),
  sec(3, "errors object: name required and not already used; price a number above 0; cycle weekly, monthly or yearly", '''
// Problems with a new subscription. An empty object means it is valid.
function validateSubscription({ name, price, cycle }, subs) {
  const errors = {};
  if (!name || name.trim() === "") errors.name = "Enter a name.";
  else if (subs.some((s) => s.name.toLowerCase() === name.trim().toLowerCase())) errors.name = "You already have " + name.trim() + ".";
  if (!(Number(price) > 0)) errors.price = "Enter a price above 0.";
  if (!["weekly", "monthly", "yearly"].includes(cycle)) errors.cycle = "Choose weekly, monthly or yearly.";
  return errors;
}
''', ret="{}"),
 ],
 app=[sec(0, "", '''
let subs = SUBSCRIPTIONS;
const cancelled = new Set();
const $ = (id) => document.querySelector("#" + id);
const money = (n) => "$" + n.toFixed(2);

function render() {
  $("rows").innerHTML = "";
  for (const s of subs) {
    const tr = document.createElement("tr");
    tr.innerHTML = "<td><input type=\\"checkbox\\"></td><td></td><td></td><td class=\\"num\\"></td><td class=\\"num\\"></td>";
    const box = tr.querySelector("input");
    box.checked = cancelled.has(s.name); box.dataset.name = s.name; box.setAttribute("aria-label", "Cancel " + s.name);
    tr.children[1].textContent = s.name; tr.children[2].textContent = s.cycle + " " + money(s.price);
    tr.children[3].textContent = money(monthlyCost(s)); tr.children[4].textContent = s.lastUsedDays + " days ago";
    $("rows").append(tr);
  }
  $("total").textContent = money(totalMonthly(subs)) + " a month · " + money(totalYearly(subs)) + " a year";
  $("categories").textContent = Object.entries(byCategory(subs)).map(([k, v]) => k + " " + money(v)).join(" · ");
  $("top").textContent = "Most expensive: " + mostExpensive(subs, 3).join(", ");
  const u = unused(subs, Number($("days").value));
  $("unused").textContent = u.length ? "Not used recently: " + u.join(", ") : "Everything has been used recently.";
  const save = savings(subs, cancelled);
  $("savings").textContent = cancelled.size ? "Cancelling " + cancelled.size + " saves " + money(save.monthly) + " a month (" + money(save.yearly) + " a year)" : "Tick subscriptions to see the saving.";
}

$("rows").addEventListener("change", (event) => {
  const name = event.target.dataset.name;
  if (event.target.checked) cancelled.add(name); else cancelled.delete(name);
  render();
});
$("days").addEventListener("input", render);
$("tick-unused").addEventListener("click", () => { for (const n of unused(subs, Number($("days").value))) cancelled.add(n); render(); });
$("add-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const s = { name: $("name").value, price: $("price").value, cycle: $("cycle").value };
  const errors = validateSubscription(s, subs);
  $("add-error").textContent = Object.values(errors).join(" ");
  if (Object.keys(errors).length) return;
  subs = [...subs, { name: s.name.trim(), price: Number(s.price), cycle: s.cycle, category: "other", lastUsedDays: 0 }];
  event.target.reset(); render();
});
render();
''')],
 tests=[
  dict(stage=1, name="Monthly cost for each cycle", kind="value", expr="SUBSCRIPTIONS.map(monthlyCost)", expect=[12.99, 10.99, 8.33, 10.83, 4.99, 19]),
  dict(stage=1, name="Totals", kind="value", expr="[totalMonthly(SUBSCRIPTIONS), totalYearly(SUBSCRIPTIONS)]", expect=[67.13, 805.56]),
  dict(stage=1, name="No subscriptions cost nothing", kind="value", expr="[totalMonthly([]), totalYearly([])]", expect=[0, 0], hidden=True),
  dict(stage=2, name="Per category", kind="value", expr="byCategory(SUBSCRIPTIONS)", expect={"entertainment": 23.98, "productivity": 27.33, "news": 10.83, "health": 4.99}),
  dict(stage=2, name="Most expensive three", kind="value", expr="mostExpensive(SUBSCRIPTIONS, 3)", expect=["CodeLab", "Streamly", "TuneBox"]),
  dict(stage=2, name="Ranking does not reorder the data", kind="value", expr="(mostExpensive(SUBSCRIPTIONS, 6), SUBSCRIPTIONS[0].name)", expect="Streamly"),
  dict(stage=3, name="Unused for more than 30 days", kind="value", expr="[unused(SUBSCRIPTIONS, 30), unused(SUBSCRIPTIONS, 75)]", expect=[["TuneBox", "NewsDaily", "FitTrack"], ["FitTrack"]]),
  dict(stage=3, name="Savings from a Set of names", kind="value", expr="savings(SUBSCRIPTIONS, new Set(['TuneBox', 'NewsDaily', 'FitTrack']))", expect={"monthly": 26.81, "yearly": 321.72}),
  dict(stage=3, name="Nothing cancelled saves nothing", kind="value", expr="savings(SUBSCRIPTIONS, new Set())", expect={"monthly": 0, "yearly": 0}),
  dict(stage=3, name="Validation", kind="value", expr="[validateSubscription({ name: 'Gym', price: '30', cycle: 'monthly' }, SUBSCRIPTIONS), validateSubscription({ name: 'streamly', price: '0', cycle: 'daily' }, SUBSCRIPTIONS)]", expect=[{}, {"name": "You already have streamly.", "price": "Enter a price above 0.", "cycle": "Choose weekly, monthly or yearly."}]),
 ],
 ui=[
  dict(stage=3, name="Acceptance: totals", kind="check", code="return document.querySelector('#total').textContent === '$67.13 a month · $805.56 a year'", expectText="'$67.13 a month · $805.56 a year'"),
  dict(stage=3, name="Acceptance: ticking unused subscriptions shows the saving", kind="check", code="document.querySelector('#tick-unused').click(); return document.querySelector('#savings').textContent === 'Cancelling 3 saves $26.81 a month ($321.72 a year)'", expectText="'Cancelling 3 saves $26.81 a month ($321.72 a year)'"),
  dict(stage=3, name="Acceptance: a duplicate name is refused", kind="check", code="document.querySelector('#name').value = 'CodeLab'; document.querySelector('#price').value = '5'; document.querySelector('#add-form').requestSubmit(); return document.querySelector('#add-error').textContent === 'You already have CodeLab.'", expectText="'You already have CodeLab.'"),
 ],
 stages=[
  dict(n=1, slug="monthly-costs", title="Monthly costs", lessons=["lesson-041", "lesson-034", "lesson-014"], goal="Put every subscription on a monthly basis and total them.", concepts=["destructuring parameters", "conditional expressions", "reduce"],
       steps=["Discover the problem: different billing cycles hide the real cost.", "Implement monthlyCost with a destructured parameter.", "Implement totalMonthly and totalYearly.", "Run the tests."]),
  dict(n=2, slug="categories-and-ranking", title="Categories and ranking", lessons=["lesson-037", "lesson-028", "lesson-032"], goal="Total by category and rank by cost.", concepts=["dynamic keys", "sort copies", "slice and map"],
       steps=["Implement byCategory.", "Implement mostExpensive on a copy.", "Press Run App."]),
  dict(n=3, slug="unused-and-savings", title="Unused and savings", lessons=["lesson-045", "lesson-033", "lesson-040"], goal="Find unused subscriptions and price the saving.", concepts=["Set", "filter", "validation objects", "acceptance tests"],
       steps=["Implement unused.", "Implement savings with a Set of cancelled names.", "Implement validateSubscription.", "Run the logic and acceptance tests, then try an extension."]),
 ],
 troubleshooting=[("NewsDaily shows $2.50 a month.", "Weekly prices are multiplied by 52 and divided by 12."), ("The yearly total is off by a few cents.", "Multiply the rounded monthly total by 12, as the requirements say, and round again."), ("Ticking a box does nothing.", "savings needs a Set; check you call cancelled.has(name).")],
 extensions=["Add a 'last price increase' date and flag recent increases.", "Show each subscription's share of the total as a bar.", "Suggest switching monthly plans to yearly when the yearly price is cheaper."],
 prompts=prompts("Subscription Cost Analyzer", "explain why comparing on a monthly basis needs rounding rules.", "check monthlyCost and savings for rounding and cycle mistakes.", "suggest cheaper yearly plans."),
 sampleData={"subscriptions.json": [{"name": "Streamly", "price": 12.99, "cycle": "monthly", "monthly": 12.99}, {"name": "NewsDaily", "price": 2.5, "cycle": "weekly", "monthly": 10.83}]},
 demo="document.querySelector('#tick-unused').click();",
)

# ---------------------------------------------------------------- Project 18
SALES_CSV = "date,region,rep,product,units,unitPrice\\n2026-07-03,North,Ana,Widget,10,4.5\\n2026-07-11,South,Ben,Gadget,3,19.99\\n2026-07-19,North,Cy,Widget,7,4.5\\n2026-08-02,East,Ana,Gizmo,5,12\\n2026-08-15,South,Ben,Widget,12,4.5\\n2026-08-28,North,Cy,Gadget,2,19.99\\n2026-09-04,East,Dee,Gizmo,8,12\\n2026-09-21,North,Ana,Gadget,4,19.99"
P18 = dict(
 number=18, level=2, appTitle="Sales Data Processing Engine", logicFile="sales.js", dataFile="data.js",
 data='''
// data.js · fictional sales export (CSV text) for practice. Provided.
const SALES_CSV = "%s";
''' % SALES_CSV,
 logicIntro="sales processing. Pure functions: text in, summaries out.", appIntro=WIRING,
 summary="Parse a CSV sales export, total revenue by any column, rank the results and measure month-over-month growth.",
 problem="A sales manager exports a CSV file every month and pastes it into a spreadsheet to build the same summaries by hand. They want a tool that reads the CSV text, totals revenue by region, rep or product, ranks the totals and shows how revenue changed from month to month.",
 scope=SCOPE,
 requirements=["Parse CSV text with a header row into objects, converting units and unitPrice to numbers and skipping blank lines.", "Calculate each row's revenue (units × unit price, rounded to cents).", "List the distinct values of a column.", "Total revenue by any column and rank the totals.", "Total revenue by month and calculate the percentage change from the previous month.", "Report rows that cannot be read."],
 userStories=["As a manager, I want revenue by region in one click.", "As a manager, I want to paste next month's export and get the same report.", "As a manager, I want to know whether sales are growing."],
 acceptance=["Total revenue is $466.41 from 8 rows.", "By region: North $196.44, East $156.00, South $113.97.", "August grew 12.8% and September 14.3%."],
 layers=[{"name": "Data", "file": "data.js", "role": "A fictional CSV export as text. Provided."}, {"name": "Logic", "file": "sales.js", "role": "CSV parsing, revenue, grouping, ranking and growth. Your work."}, {"name": "Wiring", "file": "app.js", "role": "Textarea, group-by control and report tables. Provided."}],
 flow="CSV text → parseCsv → rows → revenue / uniqueValues / sumBy(key) → ranked; monthlyRevenue → growth → render",
 html='''
<main class="app">
  <h1>Sales Data Processing Engine</h1>
  <div class="field"><label for="csv">CSV export</label><textarea id="csv" rows="6" spellcheck="false"></textarea></div>
  <div class="row"><div class="field"><label for="group">Group revenue by</label><select id="group"><option value="region">Region</option><option value="rep">Rep</option><option value="product">Product</option></select></div><button type="button" id="run">Process</button></div>
  <p id="summary" role="status"></p>
  <table><thead><tr><th id="group-head">Region</th><th class="num">Revenue</th></tr></thead><tbody id="groups"></tbody></table>
  <h2>Month over month</h2>
  <table><thead><tr><th>Month</th><th class="num">Revenue</th><th class="num">Change</th></tr></thead><tbody id="months"></tbody></table>
</main>
''',
 css="textarea { width: 100%; font-family: ui-monospace, monospace; font-size: .85rem; }",
 logic=[
  sec(1, "split into lines, skip blank ones; the first non-blank line is the header; build an object per line; convert units and unitPrice with Number; report bad lines by their line number", '''
// Parses CSV text with a header row. Returns { rows, errors } where errors lists unreadable line numbers.
function parseCsv(text) {
  const rows = [], errors = [];
  let keys = null;
  text.split("\\n").forEach((raw, i) => {
    const line = raw.trim();
    if (line === "") return;
    if (keys === null) { keys = line.split(","); return; }
    const values = line.split(",");
    const row = Object.fromEntries(keys.map((k, j) => [k, values[j]]));
    row.units = Number(row.units);
    row.unitPrice = Number(row.unitPrice);
    if (values.length !== keys.length || !Number.isFinite(row.units) || !Number.isFinite(row.unitPrice)) errors.push(i + 1);
    else rows.push(row);
  });
  return { rows, errors };
}
''', ret="{ rows: [], errors: [] }"),
  sec(1, "units × unitPrice rounded to cents", '''
// Revenue for one row.
function revenue({ units, unitPrice }) {
  return Math.round(units * unitPrice * 100) / 100;
}
''', ret="0"),
  sec(1, "sum of revenue for all rows, rounded", '''
// Total revenue.
function totalRevenue(rows) {
  return Math.round(rows.reduce((sum, r) => sum + revenue(r), 0) * 100) / 100;
}
''', ret="0"),
  sec(2, "the distinct values of a column, sorted (use a Set)", '''
// Distinct values in a column, sorted.
function uniqueValues(rows, key) {
  return [...new Set(rows.map((r) => r[key]))].sort();
}
''', ret="[]"),
  sec(2, "use a Map from the column value to the revenue total; return a plain object with rounded totals", '''
// Revenue per value of a column: { North: 196.44, ... }.
function sumBy(rows, key) {
  const totals = new Map();
  for (const r of rows) totals.set(r[key], (totals.get(r[key]) ?? 0) + revenue(r));
  return Object.fromEntries([...totals].map(([k, v]) => [k, Math.round(v * 100) / 100]));
}
''', ret="{}"),
  sec(2, "Object.entries sorted by total (highest first) as [{ key, total }]", '''
// Totals ranked from highest to lowest.
function ranked(totals) {
  return Object.entries(totals).map(([key, total]) => ({ key, total })).sort((a, b) => b.total - a.total);
}
''', ret="[]"),
  sec(3, "total revenue per month using date.slice(0, 7); months in date order", '''
// Revenue per month in date order: [{ month, total }].
function monthlyRevenue(rows) {
  const totals = sumBy(rows.map((r) => ({ ...r, month: r.date.slice(0, 7) })), "month");
  return Object.keys(totals).sort().map((month) => ({ month, total: totals[month] }));
}
''', ret="[]"),
  sec(3, "add change: null for the first month, then (this − previous) ÷ previous × 100 rounded to one decimal", '''
// Adds the percentage change from the previous month.
function growth(months) {
  return months.map((m, i) => ({ ...m, change: i === 0 ? null : Math.round((m.total - months[i - 1].total) / months[i - 1].total * 1000) / 10 }));
}
''', ret="months.map((m) => ({ ...m, change: null }))"),
 ],
 app=[sec(0, "", '''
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
    const tr = document.createElement("tr"); tr.innerHTML = "<td></td><td class=\\"num\\"></td>";
    tr.children[0].textContent = k; tr.children[1].textContent = money(total); $("groups").append(tr);
  }
  $("months").innerHTML = "";
  for (const m of growth(monthlyRevenue(rows))) {
    const tr = document.createElement("tr"); tr.innerHTML = "<td></td><td class=\\"num\\"></td><td class=\\"num\\"></td>";
    tr.children[0].textContent = m.month; tr.children[1].textContent = money(m.total);
    tr.children[2].textContent = m.change === null ? "–" : (m.change > 0 ? "+" : "") + m.change + "%";
    $("months").append(tr);
  }
}
$("run").addEventListener("click", run);
$("group").addEventListener("change", run);
run();
''')],
 tests=[
  dict(stage=1, name="Parsing gives 8 rows with numbers", kind="value", expr="(() => { const { rows, errors } = parseCsv(SALES_CSV); return [rows.length, errors, rows[0]]; })()", expect=[8, [], {"date": "2026-07-03", "region": "North", "rep": "Ana", "product": "Widget", "units": 10, "unitPrice": 4.5}]),
  dict(stage=1, name="Blank lines are skipped and bad lines reported", kind="value", expr="(() => { const r = parseCsv('a,units,unitPrice\\n\\nx,2,3\\ny,two,3\\nz,1'); return [r.rows.length, r.errors]; })()", expect=[1, [4, 5]]),
  dict(stage=1, name="Row revenue", kind="value", expr="[revenue({ units: 3, unitPrice: 19.99 }), revenue({ units: 10, unitPrice: 4.5 })]", expect=[59.97, 45]),
  dict(stage=1, name="Total revenue", kind="value", expr="totalRevenue(parseCsv(SALES_CSV).rows)", expect=466.41),
  dict(stage=2, name="Distinct reps", kind="value", expr="uniqueValues(parseCsv(SALES_CSV).rows, 'rep')", expect=["Ana", "Ben", "Cy", "Dee"]),
  dict(stage=2, name="Revenue by region", kind="value", expr="sumBy(parseCsv(SALES_CSV).rows, 'region')", expect={"North": 196.44, "South": 113.97, "East": 156}),
  dict(stage=2, name="Ranked by rep", kind="value", expr="ranked(sumBy(parseCsv(SALES_CSV).rows, 'rep')).map((r) => r.key)", expect=["Ana", "Ben", "Dee", "Cy"]),
  dict(stage=3, name="Monthly revenue in order", kind="value", expr="monthlyRevenue(parseCsv(SALES_CSV).rows)", expect=[{"month": "2026-07", "total": 136.47}, {"month": "2026-08", "total": 153.98}, {"month": "2026-09", "total": 175.96}]),
  dict(stage=3, name="Growth", kind="value", expr="growth(monthlyRevenue(parseCsv(SALES_CSV).rows)).map((m) => m.change)", expect=[None, 12.8, 14.3]),
  dict(stage=3, name="A fall is negative", kind="value", expr="growth([{ month: 'a', total: 200 }, { month: 'b', total: 150 }])[1].change", expect=-25, hidden=True),
 ],
 ui=[
  dict(stage=3, name="Acceptance: summary and region ranking", kind="check", code="const rows = [...document.querySelectorAll('#groups tr')].map((r) => r.textContent); return document.querySelector('#summary').textContent === '8 rows · $466.41 revenue · 4 reps' && rows.join(' / ') === 'North$196.44 / East$156.00 / South$113.97'", expectText="8 rows, $466.41, North/East/South"),
  dict(stage=3, name="Acceptance: month-over-month growth", kind="check", code="return [...document.querySelectorAll('#months tr td:last-child')].map((t) => t.textContent).join() === '–,+12.8%,+14.3%'", expectText="–, +12.8%, +14.3%"),
  dict(stage=3, name="Acceptance: a pasted bad line is reported", kind="check", code="const c = document.querySelector('#csv'); c.value = c.value + '\\n2026-09-30,West,Eve,Widget,many,4.5'; document.querySelector('#run').click(); return document.querySelector('#summary').textContent.endsWith('could not read line 10')", expectText="'could not read line 10'"),
 ],
 stages=[
  dict(n=1, slug="parse", title="Parse the export", lessons=["lesson-007", "lesson-041", "lesson-037"], goal="Turn CSV text into objects and calculate revenue.", concepts=["split and trim", "array destructuring", "Object.fromEntries", "Number"],
       steps=["Discover the problem: the same report built by hand every month.", "Implement parseCsv: header row, objects per line, numbers converted, bad lines reported.", "Implement revenue and totalRevenue.", "Run the tests."]),
  dict(n=2, slug="group-and-rank", title="Group and rank", lessons=["lesson-045", "lesson-034", "lesson-028"], goal="Total revenue by any column and rank it.", concepts=["Set", "Map", "Object.entries", "sorting"],
       steps=["Implement uniqueValues with a Set.", "Implement sumBy with a Map.", "Implement ranked.", "Press Run App and switch the grouping."]),
  dict(n=3, slug="growth", title="Month over month", lessons=["lesson-035", "lesson-032", "lesson-044"], goal="Measure how revenue changes each month.", concepts=["pipelines", "map with index", "null for missing values", "acceptance tests"],
       steps=["Implement monthlyRevenue by reusing sumBy.", "Implement growth with the previous month.", "Run the logic and acceptance tests.", "Try an extension challenge."]),
 ],
 troubleshooting=[("Every unit count is text such as '10'.", "CSV values are strings: convert units and unitPrice with Number."), ("A blank last line becomes an empty row.", "Filter out empty lines after trimming."), ("Months come out in the wrong order.", "Sort the month keys; ISO dates sort correctly as text.")],
 extensions=["Support quoted values that contain commas.", "Group by two columns, such as region and product.", "Export the grouped table as CSV text."],
 prompts=prompts("Sales Data Processing Engine", "explain how Object.fromEntries turns a header row and a line into an object.", "check my parseCsv for lines it reads wrongly.", "group by two columns at once."),
 sampleData={"report.json": {"rows": 8, "total": 466.41, "byRegion": {"North": 196.44, "East": 156, "South": 113.97}}},
 demo="document.querySelector('#group').value = 'product'; document.querySelector('#group').dispatchEvent(new Event('change'));",
)

# ---------------------------------------------------------------- Project 19
P19 = dict(
 number=19, level=2, appTitle="Survey Results Analyzer", logicFile="survey.js", dataFile="data.js",
 data='''
// data.js · fictional survey responses for practice. Provided.
const RESPONSES = [
  { id: 1, team: "Sales", satisfaction: 4, recommend: 9, features: ["search", "reports"], comment: "Search is fast and the reports help" },
  { id: 2, team: "Support", satisfaction: 2, recommend: 5, features: ["reports"], comment: "Reports are slow to load" },
  { id: 3, team: "Sales", satisfaction: 5, recommend: 10, features: ["search", "export"], comment: "Love the search" },
  { id: 4, team: "Support", satisfaction: 3, recommend: 7, features: [], comment: "Export would help" },
  { id: 5, team: "Ops", satisfaction: 4, recommend: 8, features: ["export", "reports"], comment: "Reports are useful but slow" },
  { id: 6, team: "Ops", satisfaction: 1, recommend: 3, features: ["search"], comment: "Search results are confusing" },
  { id: 7, team: "Sales", satisfaction: 5, recommend: 9, features: ["reports"], comment: "Great reports" },
  { id: 8, team: "Support", satisfaction: 4, recommend: 8, features: ["search", "reports"], comment: "Search works well" },
];
const STOPWORDS = ["is", "and", "the", "are", "to", "but", "would"];
''',
 logicIntro="survey analysis. Pure functions over the responses.", appIntro=WIRING,
 summary="Summarise survey responses: average and distribution of ratings, feature popularity, a Net Promoter Score, the most common comment words and team comparisons.",
 problem="A product team ran a short survey. They want the average satisfaction and how the 1–5 ratings are spread, which features people use most, the Net Promoter Score from the 0–10 'would you recommend' question, the words that come up most in comments, and a comparison between teams.",
 scope=SCOPE,
 requirements=["Average any numeric answer (one decimal).", "Count ratings 1 to 5.", "Count feature mentions across multi-select answers and rank them.", "Calculate the Net Promoter Score: % promoters (9–10) minus % detractors (0–6), rounded.", "Count comment words, ignoring capitals, punctuation, stop words and words shorter than 3 letters.", "Average an answer per team."],
 userStories=["As a product manager, I want the NPS without a spreadsheet.", "As a designer, I want to know which feature is used most.", "As a team lead, I want to compare satisfaction between teams."],
 acceptance=["Average satisfaction is 3.5; ratings 1–5 are 1, 1, 1, 3, 2.", "Features: reports 5, search 4, export 2.", "NPS is 13.", "Top words: reports 4, search 4, help 2, slow 2."],
 layers=[{"name": "Data", "file": "data.js", "role": "Fictional responses and stop words. Provided."}, {"name": "Logic", "file": "survey.js", "role": "Averages, counts, NPS, word frequency and team comparison. Your work."}, {"name": "Wiring", "file": "app.js", "role": "Renders the report and the team selector. Provided."}],
 flow="RESPONSES → averageOf / ratingCounts / featureRanking / nps / topWords / byTeam → render",
 html='''
<main class="app">
  <h1>Survey Results Analyzer</h1>
  <p id="headline" class="big" role="status"></p>
  <h2>Satisfaction ratings</h2>
  <ul id="ratings" class="bars"></ul>
  <h2>Features used</h2>
  <p id="features"></p>
  <h2>Most common words in comments</h2>
  <p id="words"></p>
  <h2>By team</h2>
  <div class="row"><div class="field"><label for="measure">Compare</label><select id="measure"><option value="satisfaction">Satisfaction (1–5)</option><option value="recommend">Recommend (0–10)</option></select></div></div>
  <p id="teams"></p>
</main>
''',
 css=".big { font-size: 1.2rem; font-weight: 700; }\n.bars { list-style: none; padding: 0; } .bars li { display: flex; gap: 8px; align-items: center; } .bars .bar { background: #2f5bd3; height: 14px; border-radius: 4px; }",
 logic=[
  sec(1, "average of r[key] across the responses, one decimal; 0 for none", '''
// Average of a numeric answer, to one decimal place.
function averageOf(responses, key) {
  if (responses.length === 0) return 0;
  return Math.round(responses.reduce((sum, r) => sum + r[key], 0) / responses.length * 10) / 10;
}
''', ret="0"),
  sec(1, "an array of five counts: index 0 for rating 1 … index 4 for rating 5", '''
// How many responses gave each satisfaction rating from 1 to 5.
function ratingCounts(responses) {
  const counts = [0, 0, 0, 0, 0];
  for (const { satisfaction } of responses) counts[satisfaction - 1]++;
  return counts;
}
''', ret="[0, 0, 0, 0, 0]"),
  sec(2, "flatMap the features, count them in a Map, return [{ feature, count }] sorted by count then name", '''
// Feature mentions, most used first.
function featureRanking(responses) {
  const counts = new Map();
  for (const f of responses.flatMap((r) => r.features)) counts.set(f, (counts.get(f) ?? 0) + 1);
  return [...counts].map(([feature, count]) => ({ feature, count })).sort((a, b) => b.count - a.count || a.feature.localeCompare(b.feature));
}
''', ret="[]"),
  sec(2, "promoters score 9–10, detractors 0–6; NPS = (promoters − detractors) ÷ total × 100, rounded", '''
// Net Promoter Score from the 0–10 recommend answers.
function nps(responses) {
  if (responses.length === 0) return 0;
  const promoters = responses.filter((r) => r.recommend >= 9).length;
  const detractors = responses.filter((r) => r.recommend <= 6).length;
  return Math.round((promoters - detractors) / responses.length * 100);
}
''', ret="0"),
  sec(3, "lower-case each comment, split on anything that is not a letter, drop stop words and words under 3 letters, count, sort by count then word, take n", '''
// The n most common comment words: [{ word, count }].
function topWords(responses, stopwords, n) {
  const skip = new Set(stopwords);
  const counts = {};
  for (const { comment } of responses) {
    for (const word of comment.toLowerCase().split(/[^a-z]+/)) {
      if (word.length < 3 || skip.has(word)) continue;
      counts[word] = (counts[word] ?? 0) + 1;
    }
  }
  return Object.entries(counts).map(([word, count]) => ({ word, count })).sort((a, b) => b.count - a.count || a.word.localeCompare(b.word)).slice(0, n);
}
''', ret="[]"),
  sec(3, "group responses by team, then average the key for each team; return { team: average }", '''
// Average of an answer per team.
function byTeam(responses, key) {
  const groups = {};
  for (const r of responses) (groups[r.team] ??= []).push(r);
  return Object.fromEntries(Object.entries(groups).map(([team, list]) => [team, averageOf(list, key)]));
}
''', ret="{}"),
 ],
 app=[sec(0, "", '''
const $ = (id) => document.querySelector("#" + id);

function render() {
  $("headline").textContent = RESPONSES.length + " responses · satisfaction " + averageOf(RESPONSES, "satisfaction") + " / 5 · NPS " + nps(RESPONSES);
  const counts = ratingCounts(RESPONSES), max = Math.max(1, ...counts);
  $("ratings").innerHTML = "";
  counts.forEach((n, i) => {
    const li = document.createElement("li");
    li.innerHTML = "<span></span><span class=\\"bar\\"></span><span></span>";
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
''')],
 tests=[
  dict(stage=1, name="Average satisfaction and recommendation", kind="value", expr="[averageOf(RESPONSES, 'satisfaction'), averageOf(RESPONSES, 'recommend'), averageOf([], 'x')]", expect=[3.5, 7.4, 0]),
  dict(stage=1, name="Rating counts", kind="value", expr="ratingCounts(RESPONSES)", expect=[1, 1, 1, 3, 2]),
  dict(stage=2, name="Feature ranking", kind="value", expr="featureRanking(RESPONSES)", expect=[{"feature": "reports", "count": 5}, {"feature": "search", "count": 4}, {"feature": "export", "count": 2}]),
  dict(stage=2, name="Net Promoter Score", kind="value", expr="nps(RESPONSES)", expect=13),
  dict(stage=2, name="NPS extremes", kind="value", expr="[nps([{ recommend: 10 }]), nps([{ recommend: 6 }]), nps([{ recommend: 8 }]), nps([])]", expect=[100, -100, 0, 0]),
  dict(stage=3, name="Top words", kind="value", expr="topWords(RESPONSES, STOPWORDS, 4)", expect=[{"word": "reports", "count": 4}, {"word": "search", "count": 4}, {"word": "help", "count": 2}, {"word": "slow", "count": 2}]),
  dict(stage=3, name="Words ignore punctuation and capitals", kind="value", expr="topWords([{ comment: 'Slow! SLOW, slow?? ok' }], [], 2)", expect=[{"word": "slow", "count": 3}]),
  dict(stage=3, name="Average per team", kind="value", expr="[byTeam(RESPONSES, 'satisfaction'), byTeam(RESPONSES, 'recommend')]", expect=[{"Sales": 4.7, "Support": 3, "Ops": 2.5}, {"Sales": 9.3, "Support": 6.7, "Ops": 5.5}]),
 ],
 ui=[
  dict(stage=3, name="Acceptance: headline", kind="check", code="return document.querySelector('#headline').textContent === '8 responses · satisfaction 3.5 / 5 · NPS 13'", expectText="'8 responses · satisfaction 3.5 / 5 · NPS 13'"),
  dict(stage=3, name="Acceptance: features and words", kind="check", code="return document.querySelector('#features').textContent === 'reports 5 · search 4 · export 2' && document.querySelector('#words').textContent === 'reports 4 · search 4 · help 2 · slow 2'", expectText="feature and word rankings"),
  dict(stage=3, name="Acceptance: switching the team measure", kind="check", code="const m = document.querySelector('#measure'); m.value = 'recommend'; m.dispatchEvent(new Event('change')); return document.querySelector('#teams').textContent === 'Sales 9.3 · Support 6.7 · Ops 5.5'", expectText="'Sales 9.3 · Support 6.7 · Ops 5.5'"),
 ],
 stages=[
  dict(n=1, slug="ratings", title="Ratings", lessons=["lesson-034", "lesson-041", "lesson-029"], goal="Average answers and count the ratings.", concepts=["reduce", "destructuring in loops", "arrays as counters"],
       steps=["Discover the problem: a survey nobody has time to analyse.", "Implement averageOf for any key.", "Implement ratingCounts with an array of five counters.", "Run the tests."]),
  dict(n=2, slug="features-and-nps", title="Features and NPS", lessons=["lesson-045", "lesson-033", "lesson-035"], goal="Rank features and calculate the Net Promoter Score.", concepts=["flatMap", "Map", "filter with counts"],
       steps=["Implement featureRanking with flatMap and a Map.", "Implement nps.", "Press Run App."]),
  dict(n=3, slug="words-and-teams", title="Words and teams", lessons=["lesson-007", "lesson-044", "lesson-037"], goal="Find common comment words and compare teams.", concepts=["split with a pattern", "Set of stop words", "??=", "Object.fromEntries", "acceptance tests"],
       steps=["Implement topWords.", "Implement byTeam by grouping, then averaging.", "Run the logic and acceptance tests.", "Try an extension challenge."]),
 ],
 troubleshooting=[("'reports' and 'Reports' are counted separately.", "Lower-case comments before splitting."), ("Empty strings appear as words.", "Splitting on punctuation leaves empty pieces; skip words under 3 letters."), ("NPS is a fraction.", "Multiply by 100 and round.")],
 extensions=["Show the NPS for each team.", "Let the user add stop words in the page.", "Show two-word phrases (bigrams) as well as single words."],
 prompts=prompts("Survey Results Analyzer", "explain how flatMap helps with multi-select answers.", "check my word counting for punctuation and capital-letter problems.", "show the NPS for each team."),
 sampleData={"summary.json": {"responses": 8, "satisfaction": 3.5, "nps": 13, "features": {"reports": 5, "search": 4, "export": 2}}},
)

# ---------------------------------------------------------------- Project 20 (Level 2 capstone)
P20 = dict(
 number=20, level=2, appTitle="Business Data Analytics Toolkit", logicFile="analytics.js", dataFile="data.js",
 data='''
// data.js · fictional customers and orders for practice. Provided.
const CUSTOMERS = [
  { id: "c1", name: "Aurora Cafe", country: "CA" },
  { id: "c2", name: "Birch Books", country: "US" },
  { id: "c3", name: "Cobalt Gym", country: "CA" },
  { id: "c4", name: "Dune Design", country: "UK" },
];
const ORDERS = [
  { id: "o1", customerId: "c1", date: "2026-07-05", items: [{ sku: "BEAN", qty: 10, price: 12 }, { sku: "CUP", qty: 50, price: 0.4 }] },
  { id: "o2", customerId: "c2", date: "2026-07-18", items: [{ sku: "PAPER", qty: 20, price: 3.5 }] },
  { id: "o3", customerId: "c1", date: "2026-08-02", items: [{ sku: "BEAN", qty: 12, price: 12 }] },
  { id: "o4", customerId: "c3", date: "2026-08-14", items: [{ sku: "TOWEL", qty: 30, price: 4 }] },
  { id: "o5", customerId: "c4", date: "2026-08-30", items: [{ sku: "PAPER", qty: 10, price: 3.5 }, { sku: "INK", qty: 2, price: 25 }] },
  { id: "o6", customerId: "c2", date: "2026-09-09", items: [{ sku: "PAPER", qty: 30, price: 3.5 }] },
  { id: "o7", customerId: "c1", date: "2026-09-21", items: [{ sku: "BEAN", qty: 8, price: 12 }, { sku: "CUP", qty: 100, price: 0.4 }] },
  { id: "o8", customerId: "c9", date: "2026-09-25", items: [{ sku: "INK", qty: 1, price: 25 }] },
];
''',
 logicIntro="analytics logic. Pure functions and small closures over the order data.", appIntro=WIRING,
 summary="The Level 2 capstone: join orders to customers, total revenue by month, country, customer and product, and filter everything by date range and country with closures.",
 problem="A small wholesaler has customers and orders in two separate lists, and one order even points to a customer who was deleted. The owner wants key figures (orders, revenue, average order value, customers), revenue by month and country, the best customers and products, a repeat-customer rate, and the ability to filter all of it by dates and country.",
 scope=SCOPE + " This capstone combines everything from Level 2: collections, array methods, objects, modern syntax and closures.",
 requirements=["Total each order from its items.", "Join orders to customers with a Map, marking missing customers as Unknown.", "Total revenue by any grouping function (month, country).", "Calculate the average order value.", "Rank customers (orders and revenue) and products (revenue).", "Calculate the repeat-customer rate.", "Create a reusable filter from a date range and country (a closure).", "Validate the date range."],
 userStories=["As the owner, I want revenue per month for the quarter.", "As the owner, I want my best customers and products.", "As the owner, I want the same figures for Canada in August only."],
 acceptance=["All orders: 8 orders, $825.00 revenue, $103.13 average, 5 customers.", "Aurora Cafe is the top customer with 3 orders and $420.00.", "BEAN is the top product with $360.00.", "August only: 3 orders and $349.00.", "A start date after the end date shows 'The start date must be before the end date.'"],
 layers=[{"name": "Data", "file": "data.js", "role": "Fictional customers and orders. Provided."}, {"name": "Logic", "file": "analytics.js", "role": "Totals, join, grouping, rankings, repeat rate, filters and KPIs. Your work."}, {"name": "Wiring", "file": "app.js", "role": "Filter form, KPI tiles and report tables. Provided."}],
 flow="ORDERS + CUSTOMERS → enrichOrders → createFilter(options) → filter → kpis / revenueBy(month) / revenueBy(country) / customerStats / topProducts → render",
 html='''
<main class="app">
  <h1>Business Data Analytics Toolkit</h1>
  <form id="filter-form" class="row" novalidate>
    <div class="field"><label for="from">From</label><input id="from" type="date" value="2026-07-01"></div>
    <div class="field"><label for="to">To</label><input id="to" type="date" value="2026-09-30"></div>
    <div class="field"><label for="country">Country</label><select id="country"><option value="">All</option><option>CA</option><option>US</option><option>UK</option></select></div>
    <button type="submit">Apply</button>
  </form>
  <p id="filter-error" class="error" aria-live="polite"></p>
  <dl class="kpis" id="kpis" aria-live="polite"></dl>
  <h2>Revenue by month</h2><p id="months"></p>
  <h2>Revenue by country</h2><p id="countries"></p>
  <h2>Customers</h2>
  <table><thead><tr><th>Customer</th><th class="num">Orders</th><th class="num">Revenue</th></tr></thead><tbody id="customers"></tbody></table>
  <h2>Products</h2><p id="products"></p>
</main>
''',
 css=".kpis { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; } .kpis div { border: 1px solid #dde2ea; border-radius: 10px; padding: 8px; } .kpis dt { font-size: .85rem; color: #5b6475; } .kpis dd { margin: 0; font-size: 1.2rem; font-weight: 700; }",
 logic=[
  sec(1, "sum qty × price over the items, rounded to cents", '''
// Total of one order.
function orderTotal({ items }) {
  return Math.round(items.reduce((sum, { qty, price }) => sum + qty * price, 0) * 100) / 100;
}
''', ret="0"),
  sec(1, "build a Map from id to customer, then map each order to { ...order, total, customer, country }; unknown customers are \"Unknown\" and \"?\"", '''
// Orders joined to their customers, with totals.
function enrichOrders(orders, customers) {
  const byId = new Map(customers.map((c) => [c.id, c]));
  return orders.map((o) => {
    const c = byId.get(o.customerId);
    return { ...o, total: orderTotal(o), customer: c?.name ?? "Unknown", country: c?.country ?? "?" };
  });
}
''', ret="orders.map((o) => ({ ...o, total: 0, customer: \"Unknown\", country: \"?\" }))"),
  sec(2, "group by keyFn(order) and add the totals; round each; return a plain object", '''
// Revenue per group. keyFn turns an order into its group, for example (o) => o.country.
function revenueBy(enriched, keyFn) {
  const totals = {};
  for (const o of enriched) {
    const key = keyFn(o);
    totals[key] = Math.round(((totals[key] ?? 0) + o.total) * 100) / 100;
  }
  return totals;
}
''', ret="{}"),
  sec(2, "total revenue ÷ number of orders, rounded to cents; 0 for none", '''
// Average order value.
function averageOrderValue(enriched) {
  if (enriched.length === 0) return 0;
  return Math.round(enriched.reduce((sum, o) => sum + o.total, 0) / enriched.length * 100) / 100;
}
''', ret="0"),
  sec(3, "group by customer name: { customer, orders, revenue }, sorted by revenue (highest first)", '''
// Orders and revenue per customer, best first.
function customerStats(enriched) {
  const stats = new Map();
  for (const { customer, total } of enriched) {
    const s = stats.get(customer) ?? { customer, orders: 0, revenue: 0 };
    stats.set(customer, { ...s, orders: s.orders + 1, revenue: Math.round((s.revenue + total) * 100) / 100 });
  }
  return [...stats.values()].sort((a, b) => b.revenue - a.revenue);
}
''', ret="[]"),
  sec(3, "flatMap every item, total qty × price per sku, return [{ sku, revenue }] best first", '''
// Revenue per product, best first.
function topProducts(orders) {
  const totals = {};
  for (const { sku, qty, price } of orders.flatMap((o) => o.items)) totals[sku] = Math.round(((totals[sku] ?? 0) + qty * price) * 100) / 100;
  return Object.entries(totals).map(([sku, revenue]) => ({ sku, revenue })).sort((a, b) => b.revenue - a.revenue);
}
''', ret="[]"),
  sec(3, "percentage (whole number) of distinct customerIds that placed more than one order", '''
// Share of customers who ordered more than once, as a whole-number percentage.
function repeatRate(orders) {
  const counts = new Map();
  for (const { customerId } of orders) counts.set(customerId, (counts.get(customerId) ?? 0) + 1);
  if (counts.size === 0) return 0;
  const repeat = [...counts.values()].filter((n) => n > 1).length;
  return Math.round(repeat / counts.size * 100);
}
''', ret="0"),
  sec(4, "return a function (order) => boolean that remembers from, to and country; empty values mean no limit", '''
// A reusable filter (a closure) for a date range and a country.
function createFilter({ from = "", to = "", country = "" } = {}) {
  return (order) => (from === "" || order.date >= from) && (to === "" || order.date <= to) && (country === "" || order.country === country);
}
''', ret="() => true"),
  sec(4, "{ orders, revenue, average, customers } where customers counts distinct customerIds", '''
// Key figures for a list of enriched orders.
function kpis(enriched) {
  return {
    orders: enriched.length,
    revenue: Math.round(enriched.reduce((sum, o) => sum + o.total, 0) * 100) / 100,
    average: averageOrderValue(enriched),
    customers: new Set(enriched.map((o) => o.customerId)).size,
  };
}
''', ret="{ orders: enriched.length, revenue: 0, average: 0, customers: 0 }"),
  sec(4, "both dates may be empty; if both are set, from must not be after to", '''
// Checks a date range (YYYY-MM-DD text). Returns "" when valid, or a message.
function validateRange(from, to) {
  if (from !== "" && to !== "" && from > to) return "The start date must be before the end date.";
  return "";
}
''', ret='""'),
 ],
 app=[sec(0, "", '''
const $ = (id) => document.querySelector("#" + id);
const money = (n) => "$" + n.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
const ALL = enrichOrders(ORDERS, CUSTOMERS);

function render() {
  const error = validateRange($("from").value, $("to").value);
  $("filter-error").textContent = error;
  if (error) return;
  const keep = createFilter({ from: $("from").value, to: $("to").value, country: $("country").value });
  const shown = ALL.filter(keep);
  const k = kpis(shown);
  $("kpis").innerHTML = "";
  for (const [label, value] of [["Orders", k.orders], ["Revenue", money(k.revenue)], ["Average order", money(k.average)], ["Customers", k.customers]]) {
    const d = document.createElement("div"); d.innerHTML = "<dt></dt><dd></dd>"; d.children[0].textContent = label; d.children[1].textContent = value; $("kpis").append(d);
  }
  $("months").textContent = Object.entries(revenueBy(shown, (o) => o.date.slice(0, 7))).map(([m, v]) => m + " " + money(v)).join(" · ") || "No orders.";
  $("countries").textContent = Object.entries(revenueBy(shown, (o) => o.country)).map(([c, v]) => c + " " + money(v)).join(" · ") || "No orders.";
  $("customers").innerHTML = "";
  for (const s of customerStats(shown)) {
    const tr = document.createElement("tr"); tr.innerHTML = "<td></td><td class=\\"num\\"></td><td class=\\"num\\"></td>";
    tr.children[0].textContent = s.customer; tr.children[1].textContent = s.orders; tr.children[2].textContent = money(s.revenue);
    $("customers").append(tr);
  }
  $("products").textContent = topProducts(shown).map((p) => p.sku + " " + money(p.revenue)).join(" · ") + " · repeat customers " + repeatRate(shown) + "%";
}
$("filter-form").addEventListener("submit", (event) => { event.preventDefault(); render(); });
render();
''')],
 tests=[
  dict(stage=1, name="Order totals", kind="value", expr="ORDERS.map(orderTotal)", expect=[140, 70, 144, 120, 85, 105, 136, 25]),
  dict(stage=1, name="Join with customers", kind="value", expr="(() => { const e = enrichOrders(ORDERS, CUSTOMERS); return [e[0].customer, e[0].country, e[0].total, e[7].customer, e[7].country]; })()", expect=["Aurora Cafe", "CA", 140, "Unknown", "?"]),
  dict(stage=1, name="Joining does not change the orders", kind="value", expr="(enrichOrders(ORDERS, CUSTOMERS), 'total' in ORDERS[0])", expect=False, hidden=True),
  dict(stage=2, name="Revenue by month", kind="value", expr="revenueBy(enrichOrders(ORDERS, CUSTOMERS), (o) => o.date.slice(0, 7))", expect={"2026-07": 210, "2026-08": 349, "2026-09": 266}),
  dict(stage=2, name="Revenue by country", kind="value", expr="revenueBy(enrichOrders(ORDERS, CUSTOMERS), (o) => o.country)", expect={"CA": 540, "US": 175, "UK": 85, "?": 25}),
  dict(stage=2, name="Average order value", kind="value", expr="[averageOrderValue(enrichOrders(ORDERS, CUSTOMERS)), averageOrderValue([])]", expect=[103.13, 0]),
  dict(stage=3, name="Customer ranking", kind="value", expr="customerStats(enrichOrders(ORDERS, CUSTOMERS)).slice(0, 2)", expect=[{"customer": "Aurora Cafe", "orders": 3, "revenue": 420}, {"customer": "Birch Books", "orders": 2, "revenue": 175}]),
  dict(stage=3, name="Product ranking", kind="value", expr="topProducts(ORDERS).map((p) => p.sku + ' ' + p.revenue)", expect=["BEAN 360", "PAPER 210", "TOWEL 120", "INK 75", "CUP 60"]),
  dict(stage=3, name="Repeat-customer rate", kind="value", expr="[repeatRate(ORDERS), repeatRate([])]", expect=[40, 0]),
  dict(stage=4, name="A date-range filter (closure)", kind="value", expr="enrichOrders(ORDERS, CUSTOMERS).filter(createFilter({ from: '2026-08-01', to: '2026-08-31' })).map((o) => o.id)", expect=["o3", "o4", "o5"]),
  dict(stage=4, name="A country filter, and no filter", kind="value", expr="[enrichOrders(ORDERS, CUSTOMERS).filter(createFilter({ country: 'CA' })).length, enrichOrders(ORDERS, CUSTOMERS).filter(createFilter()).length]", expect=[4, 8]),
  dict(stage=4, name="KPIs", kind="value", expr="kpis(enrichOrders(ORDERS, CUSTOMERS))", expect={"orders": 8, "revenue": 825, "average": 103.13, "customers": 5}),
  dict(stage=4, name="Date range validation", kind="value", expr="[validateRange('2026-09-01', '2026-08-01'), validateRange('2026-08-01', '2026-08-01'), validateRange('', '2026-08-01')]", expect=["The start date must be before the end date.", "", ""]),
 ],
 ui=[
  dict(stage=4, name="Acceptance: the KPIs for all orders", kind="check", code="return [...document.querySelectorAll('#kpis dd')].map((d) => d.textContent).join(' / ') === '8 / $825.00 / $103.13 / 5'", expectText="8 / $825.00 / $103.13 / 5"),
  dict(stage=4, name="Acceptance: Aurora Cafe is the top customer", kind="check", code="return document.querySelector('#customers tr').textContent === 'Aurora Cafe3$420.00' && document.querySelector('#products').textContent.startsWith('BEAN $360.00')", expectText="Aurora Cafe 3 $420.00, BEAN first"),
  dict(stage=4, name="Acceptance: August only", kind="check", code="document.querySelector('#from').value = '2026-08-01'; document.querySelector('#to').value = '2026-08-31'; document.querySelector('#filter-form').requestSubmit(); return [...document.querySelectorAll('#kpis dd')].slice(0, 2).map((d) => d.textContent).join(' / ') === '3 / $349.00'", expectText="3 / $349.00"),
  dict(stage=4, name="Acceptance: a reversed range is refused", kind="check", code="document.querySelector('#from').value = '2026-09-01'; document.querySelector('#filter-form').requestSubmit(); return document.querySelector('#filter-error').textContent === 'The start date must be before the end date.'", expectText="range error"),
 ],
 stages=[
  dict(n=1, slug="join", title="Totals and join", lessons=["lesson-038", "lesson-045", "lesson-043"], goal="Total each order and join orders to customers.", concepts=["nested arrays", "Map lookups", "optional chaining", "nullish coalescing"],
       steps=["Discover the problem: two lists and a missing customer.", "Implement orderTotal with destructuring.", "Implement enrichOrders with a Map; handle the unknown customer.", "Run the tests."]),
  dict(n=2, slug="grouping", title="Grouping", lessons=["lesson-034", "lesson-024", "lesson-037"], goal="Total revenue by any grouping function.", concepts=["functions as arguments", "reduce", "dynamic keys"],
       steps=["Implement revenueBy with a key function.", "Implement averageOrderValue.", "Press Run App."]),
  dict(n=3, slug="rankings", title="Rankings", lessons=["lesson-035", "lesson-045", "lesson-041"], goal="Rank customers and products and measure repeat business.", concepts=["Map of objects", "flatMap", "Set sizes"],
       steps=["Implement customerStats.", "Implement topProducts with flatMap.", "Implement repeatRate.", "Run the tests."]),
  dict(n=4, slug="filters-and-kpis", title="Filters and KPIs", lessons=["lesson-048", "lesson-042", "lesson-044"], goal="Filter every report with a closure and summarise it.", concepts=["closures", "default parameters", "key figures", "acceptance tests"],
       steps=["Implement createFilter returning a function that remembers its options.", "Implement kpis and validateRange.", "Run the logic and acceptance tests.", "Complete the capstone with an extension challenge and document it."]),
 ],
 troubleshooting=[("The unknown customer crashes the join.", "byId.get returns undefined: use c?.name ?? 'Unknown'."), ("The filter ignores the dates.", "ISO dates compare correctly as text; check you return the combined condition from the inner function."), ("Revenue shows 825.0000001.", "Round totals to cents as you add them.")],
 extensions=["Add a 'compare with previous period' figure to each KPI.", "Group revenue by product within each country.", "Flag orders whose customer is missing and suggest which customer they may belong to."],
 prompts=prompts("Business Data Analytics Toolkit (Level 2 capstone)", "explain how createFilter keeps its options after it returns (a closure).", "check my join and rankings for data problems such as missing customers.", "compare each KPI with the previous period."),
 sampleData={"kpis.json": {"orders": 8, "revenue": 825, "average": 103.13, "customers": 5}},
 demo="",
)
