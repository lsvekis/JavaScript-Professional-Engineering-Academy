const city = "Oslo#north";
const res = await fetch("https://api.example.com/echo?city=" + city + "&units=f");
const echo = await res.json();
console.log("city=" + echo.query.city + " units=" + echo.query.units);
