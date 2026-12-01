function Alert(message, { tone = "info", dismissible = false } = {}) {
  const div = document.createElement("div");
  div.className = "alert " + tone;
  div.setAttribute("role", "status");
  div.append(message);
  if (dismissible) {
    const button = document.createElement("button");
    button.type = "button";
    button.textContent = "Dismiss";
    button.addEventListener("click", () => div.remove());
    div.append(" ", button);
  }
  return div;
}
const host = document.querySelector("#host");
host.append(Alert("Saved"), Alert("Payment failed", { tone: "error", dismissible: true }));
host.querySelector("button").click();
console.log(host.children.length, host.firstElementChild.className);
