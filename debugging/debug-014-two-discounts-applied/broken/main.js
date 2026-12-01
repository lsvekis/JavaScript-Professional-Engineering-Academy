const tier = "silver";
let price = 100;
switch (tier) {
  case "gold":
    price = price * 0.8;
  case "silver":
    price = price * 0.9;
  case "bronze":
    price = price * 0.95;
}
console.log("Price:", price);
