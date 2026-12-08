const res = await fetch("https://api.example.com/todos", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ title: "Water plants" })
});
if (!res.ok) console.log("Error: status " + res.status);
else console.log("Created!");
