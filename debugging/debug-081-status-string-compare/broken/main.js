async function stock(id) {
  const res = await fetch("https://api.example.com/products/" + id);
  if (res.status === "200") {
    const p = await res.json();
    return p.name + ": " + p.stock + " in stock";
  }
  return "Product " + id + ": missing";
}
console.log(await stock(1));
console.log(await stock(99));
