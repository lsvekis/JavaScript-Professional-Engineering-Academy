function loadName(callback) {
  setTimeout(() => callback("Lin"), 30);
}
loadName((name) => {
  console.log("Hello, " + name);
});
