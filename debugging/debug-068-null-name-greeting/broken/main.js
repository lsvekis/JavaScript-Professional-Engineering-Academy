function greet() {
  const name = localStorage.getItem("name");
  return "Welcome back, " + name;
}
document.getElementById("greeting").textContent = greet();
console.log(greet());
