const save = document.querySelector("#save");
save.addEventListener("click", () => console.log("validate"));
save.addEventListener("click", () => console.log("store"));
save.onclick = () => console.log("property A");
save.onclick = () => console.log("property B");
save.click();
