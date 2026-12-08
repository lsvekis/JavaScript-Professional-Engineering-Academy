function loadName(callback) {
  setTimeout(() => callback("Lin"), 30);
}
let name = "guest";
loadName((value) => {
  name = value;
});
console.log("Hello, " + name);
