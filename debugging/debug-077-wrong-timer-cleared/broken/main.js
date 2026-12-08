let visible = "none";
let hideTimer;
function notify(text) {
  clearTimeout(hideTimer);
  visible = text;
  console.log("showing: " + text);
  setTimeout(() => { visible = "none"; }, 40);
}
notify("Saved");
setTimeout(() => notify("Sent"), 10);
setTimeout(() => console.log("visible: " + visible), 30);
