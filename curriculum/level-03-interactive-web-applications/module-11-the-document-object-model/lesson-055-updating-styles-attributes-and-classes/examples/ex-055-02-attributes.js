const link = document.querySelector("#link");
console.log(link.getAttribute("href"));
link.setAttribute("href", "/shop");
link.textContent = "Shop";
const logo = document.querySelector("#logo");
logo.setAttribute("alt", "Shop logo");
console.log(link.getAttribute("href"), logo.alt);
