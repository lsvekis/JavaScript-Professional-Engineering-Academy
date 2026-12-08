const res = await fetch("https://api.example.com/echo", {
  headers: { "Accept": "application/json", "X-Request-Id": "demo-42" }
});
const echo = await res.json();
console.log(echo.headers.accept, echo.headers["x-request-id"]);
let profile = await fetch("https://api.example.com/profile");
console.log("without token:", profile.status);
profile = await fetch("https://api.example.com/profile", { headers: { Authorization: "Bearer demo-token" } });
console.log("with token:", profile.status, (await profile.json()).plan);
