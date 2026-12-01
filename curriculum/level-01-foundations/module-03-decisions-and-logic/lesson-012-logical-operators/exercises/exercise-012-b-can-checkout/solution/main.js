const itemCount = 3;
const hasAddress = true;
const paymentDeclined = false;
const canCheckout = itemCount > 0 && hasAddress && !paymentDeclined;
console.log("Can check out:", canCheckout);
