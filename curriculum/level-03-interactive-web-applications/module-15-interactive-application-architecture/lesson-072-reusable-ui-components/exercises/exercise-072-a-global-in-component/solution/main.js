const user = { name: "Ada" };
function Greeting({ name }) {
  const p = document.createElement("p");
  p.textContent = "Hello, " + name;
  return p;
}
document.querySelector("#host").append(Greeting({ name: "Lin" }));
console.log(document.querySelector("#host").textContent);
