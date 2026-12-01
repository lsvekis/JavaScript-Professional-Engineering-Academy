function createFavourites(root) {
  const load = () => JSON.parse(localStorage.getItem("favourites") ?? "[]");
  function render() { root.textContent = root.id + ": " + load().join(", "); }
  return {
    add(item) {
      localStorage.setItem("favourites", JSON.stringify([...load(), item]));
      render();
    },
    render
  };
}
const a = createFavourites(document.getElementById("w1"));
const b = createFavourites(document.getElementById("w2"));
a.add("Tea");
b.add("Mug");
a.render();
console.log(document.getElementById("w1").textContent + " | " + document.getElementById("w2").textContent);
