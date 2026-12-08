const reported = [];
function report(kind, message) {
  reported.push(kind + ": " + message);
  const banner = document.querySelector("#banner");
  banner.textContent = "Something went wrong. Your work is saved; please try again.";
  banner.hidden = false;
}
window.addEventListener("unhandledrejection", (event) => { event.preventDefault(); report("promise", event.reason.message); });
window.addEventListener("error", (event) => { event.preventDefault(); report("error", event.message.replace(/^Uncaught \w+: /, "")); });
// Simulate the two events the browser fires for uncaught problems
// (real uncaught errors would also be reported by the academy's console).
window.dispatchEvent(new ErrorEvent("error", { message: "Chart failed to draw", error: new Error("Chart failed to draw") }));
const failed = Promise.reject(new Error("Sync server unavailable"));
failed.catch(() => {});
window.dispatchEvent(new PromiseRejectionEvent("unhandledrejection", { promise: failed, reason: new Error("Sync server unavailable"), cancelable: true }));
console.log(reported);
console.log(document.querySelector("#banner").hidden);
