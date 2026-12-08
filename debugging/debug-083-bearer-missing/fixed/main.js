const token = "demo-token";
const res = await fetch("https://api.example.com/profile", { headers: { Authorization: "Bearer " + token } });
if (res.ok) console.log("Plan: " + (await res.json()).plan);
else console.log(res.status + " " + (await res.json()).error.slice(0, 16) + "...");
