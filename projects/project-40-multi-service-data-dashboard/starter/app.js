// app.js · draws the products, team, service check and request log. You write this file.

const $ = (id) => document.querySelector("#" + id);
const td = (text, cls) => Object.assign(document.createElement("td"), { textContent: text, className: cls || "" });

// Draws the products table and the statistics.
function renderProducts(products) {
  // TODO (stage 1): rows of name, category, $price (2 decimals) and stock; #stats 'n products · n in stock · stock value $x.xx'
}

// Loads everything through the client.
async function loadDashboard() {
  // TODO (stage 1): await client.getJson for /products and /users; render both; #team '3 people: Ada Park (admin), …'; show errors in #error; finally renderLog()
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
