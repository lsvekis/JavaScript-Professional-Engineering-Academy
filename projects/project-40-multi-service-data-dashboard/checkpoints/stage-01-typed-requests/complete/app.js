// app.js · draws the products, team, service check and request log. You write this file.

const $ = (id) => document.querySelector("#" + id);
const td = (text, cls) => Object.assign(document.createElement("td"), { textContent: text, className: cls || "" });

// Draws the products table and the statistics.
function renderProducts(products) {
  $("products").tBodies[0].replaceChildren(...products.map((p) => {
    const tr = document.createElement("tr");
    tr.append(td(p.name), td(p.category), td("$" + p.price.toFixed(2), "num"), td(String(p.stock), "num"));
    return tr;
  }));
  const s = productStats(products);
  $("stats").textContent = s.count + " products · " + s.inStock + " in stock · stock value $" + s.stockValue.toFixed(2);
}

// Loads everything through the client.
async function loadDashboard() {
  $("error").textContent = "";
  try {
    const products = await client.getJson("/products");
    const users = await client.getJson("/users");
    renderProducts(products);
    $("team").textContent = users.length + " people: " + users.map((u) => u.name + " (" + u.role + ")").join(", ");
  } catch (e) {
    $("error").textContent = "Could not load the dashboard: " + e.message;
  } finally {
    renderLog();
  }
}

// Checks a flaky service and shows each retry.
async function checkService() {
  // TODO (stage 2): clear #retries; withRetry(() => requestJson('/flaky?key=service&fails=2')) adding 'Attempt n failed: <error>. Retrying in <ms> ms.' per retry; then 'Service OK after <attempt> attempts' or 'Service down: <message>'
}

// The client for this page.
function createClient() {
  // TODO (stage 3): return new ApiClient({ ttlMs: 30000 })
  return { getJson: (path) => requestJson(path), log: [] };
}

// Draws the request log.
function renderLog() {
  // TODO (stage 3): one <li> per client.log entry: '<source> <path>' plus ' (<detail>)' when there is one
}

const client = createClient();
let ready = loadDashboard();
$("refresh").addEventListener("click", () => {
  ready = loadDashboard();
});
$("check").addEventListener("click", () => {
  ready = checkService();
});
