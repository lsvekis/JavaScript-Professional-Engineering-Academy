function guard(link) {
  link.addEventListener("click", (event) => {
    if (link.hasAttribute("data-external")) {
      event.preventDefault();
      console.log("Blocked: " + link.getAttribute("href"));
    }
  });
}
const home = document.querySelector("#home");
const ext = document.querySelector("#ext");
guard(home);
guard(ext);
ext.dispatchEvent(new MouseEvent("click", { cancelable: true }));
