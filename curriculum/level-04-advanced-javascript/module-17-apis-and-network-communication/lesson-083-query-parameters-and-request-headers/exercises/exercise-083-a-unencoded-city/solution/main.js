const city = "Oslo#north";
const url = new URL("https://api.example.com/echo");
url.searchParams.set("city", city);
url.searchParams.set("units", "f");
const res = await fetch(url);
const echo = await res.json();
console.log("city=" + echo.query.city + " units=" + echo.query.units);
