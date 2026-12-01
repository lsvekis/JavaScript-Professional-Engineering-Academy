function Alert(message, { tone = "info", dismissible = false } = {}) {
  // TODO: return a div with class "alert <tone>", role "status",
  // the message as text, and (if dismissible) a button "Dismiss"
  // that removes the div
}
const host = document.querySelector("#host");
host.append(Alert("Saved"), Alert("Payment failed", { tone: "error", dismissible: true }));
host.querySelector("button").click();
console.log(host.children.length, host.firstElementChild.className);
