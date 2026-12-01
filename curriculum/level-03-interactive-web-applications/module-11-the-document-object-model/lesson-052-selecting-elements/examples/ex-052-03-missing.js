const banner = document.querySelector("#banner");
console.log(banner);
console.log(banner?.textContent ?? "no banner on this page");
console.log(document.querySelectorAll(".none").length);
