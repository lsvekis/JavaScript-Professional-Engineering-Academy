const tier = "silver";
let price = 100;
switch (tier) {
  case "gold":
    price = price * 0.8;
    break;
  case "silver":
    price = price * 0.9;
    break;
  case "bronze":
    price = price * 0.95;
    break;
}
console.log("Price:", price);
