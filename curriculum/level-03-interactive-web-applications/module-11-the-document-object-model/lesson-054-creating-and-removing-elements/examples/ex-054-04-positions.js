const mix = document.querySelector("#b");
const make = (text) => Object.assign(document.createElement("li"), { textContent: text });
mix.before(make("Measure"));
mix.after(make("Bake"));
document.querySelector("#steps").prepend(make("Preheat"));
console.log([...document.querySelectorAll("#steps li")].map((li) => li.textContent).join(" > "));
