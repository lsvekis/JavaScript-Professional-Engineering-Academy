const opener = document.getElementById("open");
const dialog = document.getElementById("dialog");
const closeBtn = document.getElementById("close");
function open() { dialog.hidden = false; closeBtn.focus(); }
function close() { dialog.hidden = true; }
opener.addEventListener("click", open);
closeBtn.addEventListener("click", close);
opener.focus(); opener.click();
console.log("focus in dialog: " + (document.activeElement.id || "(body)"));
closeBtn.click();
console.log("focus after close: " + (document.activeElement.id || "(body)"));
