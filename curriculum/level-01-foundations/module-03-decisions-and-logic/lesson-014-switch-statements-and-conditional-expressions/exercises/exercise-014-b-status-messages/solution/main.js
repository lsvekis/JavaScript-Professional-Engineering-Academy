const status = "delivered";
let message;
switch (status) {
  case "pending":
    message = "Waiting for payment";
    break;
  case "shipped":
    message = "On its way";
    break;
  case "delivered":
    message = "Delivered. Enjoy!";
    break;
  default:
    message = "Status unknown";
}
console.log(message);
