const city = document.querySelector("#city");
const log = [];
city.addEventListener("input", () => log.push("input:" + city.value));
city.addEventListener("change", () => log.push("change:" + city.value));
for (const text of ["P", "Pa", "Par"]) {
  city.value = text;
  city.dispatchEvent(new Event("input"));
}
city.dispatchEvent(new Event("change"));
console.log(log.join(" "));
