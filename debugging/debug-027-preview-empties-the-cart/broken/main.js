const cart = ["Tea", "Mug", "Cake"];
const preview = cart.splice(0, 2);
console.log("Preview:", preview.join(", "));
console.log("Items in cart:", cart.length);
