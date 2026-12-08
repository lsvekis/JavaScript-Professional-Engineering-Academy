const el = document.createElement("button");
el.id = "buy";
el.className = "btn";
el.textContent = "Buy ticket";
el.addEventListener("click", () => console.log("bought"));
document.getElementById("app").append(el);
console.log("focusable:", el.tabIndex >= 0, "| role:", el.getAttribute("role") ?? el.tagName.toLowerCase());
