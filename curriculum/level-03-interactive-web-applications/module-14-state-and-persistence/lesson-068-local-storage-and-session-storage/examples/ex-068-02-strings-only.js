localStorage.setItem("visits", 1);
const visits = localStorage.getItem("visits");
console.log(visits + 1);
localStorage.setItem("visits", Number(visits) + 1);
console.log(Number(localStorage.getItem("visits")));
localStorage.setItem("muted", false);
console.log(localStorage.getItem("muted") ? "truthy" : "falsy");
