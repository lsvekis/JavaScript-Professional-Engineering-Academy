try {
  greet();
} catch (e) {
  console.log(e.name + ": " + e.message);
}
var greet = function () {
  return "hi";
};
console.log(greet());
