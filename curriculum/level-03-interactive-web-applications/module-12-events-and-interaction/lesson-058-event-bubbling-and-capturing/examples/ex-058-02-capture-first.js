const outer = document.getElementById("outer");
const btn = document.getElementById("btn");
outer.addEventListener("click", (e) => console.log("outer bubble", e.eventPhase));
outer.addEventListener("click", (e) => console.log("outer capture", e.eventPhase), { capture: true });
btn.addEventListener("click", (e) => console.log("button", e.eventPhase));
btn.click();
