const kmToMiles = (km) => Math.round(km * 0.621371 * 100) / 100;
const parseKm = (text) => { const n = Number(text); return text.trim() !== "" && Number.isFinite(n) && n >= 0 ? n : null; };
const showResult = (text) => { document.querySelector("#result").textContent = text; };
const form = document.querySelector("#conv");
form.addEventListener("submit", (event) => {
  event.preventDefault();
  const km = parseKm(form.elements.km.value);
  showResult(km === null ? "Enter a distance" : `${km} km = ${kmToMiles(km)} mi`);
});
form.requestSubmit();
console.log(document.querySelector("#result").textContent);
form.elements.km.value = "-1";
form.requestSubmit();
console.log(document.querySelector("#result").textContent);
