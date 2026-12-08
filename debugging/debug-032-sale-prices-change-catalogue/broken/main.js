const catalogue = [{ name: "Mug", price: 20 }];
const sale = catalogue.map((p) => {
  p.price = p.price / 2;
  return p;
});
console.log("Sale:", sale[0].price);
console.log("Normal:", catalogue[0].price);
