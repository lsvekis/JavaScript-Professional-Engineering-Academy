const quantityText = "abc";
const quantity = Number(quantityText);
if (quantityText.trim() === "") {
  console.log("Please enter a quantity");
} else if (Number.isNaN(quantity) || quantity < 1) {
  console.log("Quantity must be a positive number");
} else {
  console.log("Line total:", quantity * 25);
}
