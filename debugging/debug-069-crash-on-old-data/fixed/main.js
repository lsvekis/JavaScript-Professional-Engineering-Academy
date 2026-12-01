localStorage.setItem("items", "3 items");
function loadItems() {
  try {
    const data = JSON.parse(localStorage.getItem("items"));
    return Array.isArray(data) ? data : [];
  } catch {
    return [];
  }
}
const items = loadItems();
document.getElementById("count").textContent = "Items: " + items.length;
console.log("Items: " + items.length);
