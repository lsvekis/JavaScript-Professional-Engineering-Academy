function createFavourites(root, storage, key) {
  const load = () => JSON.parse(storage.getItem(key) ?? "[]");
  function render() { root.textContent = root.id + ": " + load().join(", "); }
  return {
    add(item) {
      storage.setItem(key, JSON.stringify([...load(), item]));
      render();
    },
    render
  };
}
const a = createFavourites(document.getElementById("w1"), localStorage, "fav:w1");
const b = createFavourites(document.getElementById("w2"), localStorage, "fav:w2");
a.add("Tea");
b.add("Mug");
a.render();
console.log(document.getElementById("w1").textContent + " | " + document.getElementById("w2").textContent);
