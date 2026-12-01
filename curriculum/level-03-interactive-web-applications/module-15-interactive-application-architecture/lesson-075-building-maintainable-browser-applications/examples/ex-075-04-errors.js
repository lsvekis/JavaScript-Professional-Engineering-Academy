function safely(fn, onError) {
  return (...args) => {
    try {
      return fn(...args);
    } catch (error) {
      onError(error);
    }
  };
}
const showError = (error) => {
  document.querySelector("#error").textContent = "Something went wrong: " + error.message;
  console.log("logged:", error.name);
};
const renderPrice = safely((product) => {
  document.querySelector("#app").textContent = product.name + ": $" + product.price.toFixed(2);
}, showError);
renderPrice({ name: "Lamp", price: 30 });
renderPrice({ name: "Mystery" });
console.log(document.querySelector("#app").textContent, "|", document.querySelector("#error").textContent);
