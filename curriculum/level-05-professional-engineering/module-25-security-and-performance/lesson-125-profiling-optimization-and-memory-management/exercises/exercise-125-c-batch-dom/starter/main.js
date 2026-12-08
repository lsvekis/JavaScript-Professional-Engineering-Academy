// equalise(container) sets every child's width to the widest child's current width (in px).
// It must do ALL reads (offsetWidth) before ANY writes (style.width). The counter below records the order of operations.
const bars = document.querySelector("#bars");
[40, 120, 80, 60].forEach((w) => { const d = document.createElement("div"); d.style.width = w + "px"; bars.append(d); });
const log = [];
const read = (el) => { log.push("R"); return el.offsetWidth; };
const write = (el, px) => { log.push("W"); el.style.width = px + "px"; };
function equalise(container) {
  for (const child of container.children) {
    const widest = Math.max(...[...container.children].map(read));
    write(child, widest);
  }
}
equalise(bars);
console.log([...bars.children].map((c) => c.style.width).join(" "));
console.log("switches between read and write:", log.join("").replace(/(.)\1+/g, "$1").length - 1);
