function greet() {
  const name = localStorage.getItem("name");
  return name ? "Welcome back, " + name : "Welcome!";
}
document.getElementById("greeting").textContent = greet();
console.log(greet());
