async function sendFeedback(form) {
  const res = await fetch("https://api.example.com/feedback", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(form)
  });
  const data = await res.json();
  if (res.status === 422) {
    for (const [field, message] of Object.entries(data.errors)) console.log("  " + field + ": " + message);
    return "fix the form";
  }
  return res.ok ? "thanks, " + data.name : "error " + res.status;
}
console.log(await sendFeedback({ name: "", message: "Great" }));
console.log(await sendFeedback({ name: "Lin", message: "The new search is very fast." }));
