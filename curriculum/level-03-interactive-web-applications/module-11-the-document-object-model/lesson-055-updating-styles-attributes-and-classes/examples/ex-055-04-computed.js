const msg = document.querySelector("#msg");
console.log(getComputedStyle(msg).display);
msg.classList.remove("hidden");
msg.style.color = "green";
console.log(getComputedStyle(msg).display, msg.style.color);
