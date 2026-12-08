const term = "desk & lamp #1";
const naive = "https://api.example.com/echo?q=" + term + "&page=2";
const safe = new URL("https://api.example.com/echo");
safe.searchParams.set("q", term);
safe.searchParams.set("page", "2");
console.log("naive:", new URL(naive).searchParams.get("q"), "| page:", new URL(naive).searchParams.get("page"));
console.log("safe:", safe.search);
const echo = await (await fetch(safe)).json();
console.log("server got:", echo.query.q, "| page:", echo.query.page);
