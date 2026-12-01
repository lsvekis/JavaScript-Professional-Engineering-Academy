const search = document.querySelector("#search");
search.addEventListener("keydown", (event) => {
  if (event.key === "Enter") console.log("Search for:", search.value);
  if (event.key === "Escape") {
    search.value = "";
    console.log("Cleared");
  }
});
search.value = "lamps";
search.dispatchEvent(new KeyboardEvent("keydown", { key: "Enter" }));
search.dispatchEvent(new KeyboardEvent("keydown", { key: "Escape" }));
console.log(JSON.stringify(search.value));
