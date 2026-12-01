const user = { name: "Ada" };
function Greeting() {
  const p = document.createElement("p");
  p.textContent = "Hello, " + user.name;
  return p;
}
document.querySelector("#host").append(Greeting({ name: "Lin" }));
console.log(document.querySelector("#host").textContent);
