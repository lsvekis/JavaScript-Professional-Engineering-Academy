const queue = [];
const status = document.querySelector("#status");
const log = (text) => { const li = document.createElement("li"); li.textContent = text; document.querySelector("#log").append(li); console.log(text); };
async function save(note, isOnline) {
  if (!isOnline) { queue.push(note); log("queued: " + note.title); return; }
  const res = await fetch("https://api.example.com/todos", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(note) });
  log("saved #" + (await res.json()).id + ": " + note.title);
}
window.addEventListener("offline", () => { status.textContent = "offline"; });
window.addEventListener("online", async () => {
  status.textContent = "online";
  while (queue.length) await save(queue.shift(), true);
  log("queue empty");
});
window.dispatchEvent(new Event("offline"));
await save({ title: "Buy stamps" }, false);
await save({ title: "Call Ben" }, false);
console.log("status:", status.textContent, "| queued:", queue.length);
window.dispatchEvent(new Event("online"));
await new Promise((r) => setTimeout(r, 150));
