const fields = new URLSearchParams();
fields.append("name", "Sam");
fields.append("message", "Please add a dark mode option.");
const res = await fetch("https://api.example.com/feedback", { method: "POST", body: fields });
console.log(res.status, (await res.json()).received);
const echo = await fetch("https://api.example.com/echo", { method: "PUT", body: fields });
const e = await echo.json();
console.log(e.headers["content-type"]);
console.log(e.body);
