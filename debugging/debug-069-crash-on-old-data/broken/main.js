localStorage.setItem("items", "3 items");
function loadItems() {
  return JSON.parse(localStorage.getItem("items")) ?? [];
}
const items = loadItems();
document.getElementById("count").textContent = "Items: " + items.length;
console.log("Items: " + items.length);
