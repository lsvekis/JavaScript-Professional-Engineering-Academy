const notes = document.querySelector("#notes");
notes.addEventListener("keydown", (event) => {
  if (event.ctrlKey && event.key === "s") {
    event.preventDefault();
    console.log("Saved:", notes.value);
  }
});
const press = (init) => notes.dispatchEvent(new KeyboardEvent("keydown", { cancelable: true, ...init }));
press({ key: "s" });
press({ key: "s", ctrlKey: true });
