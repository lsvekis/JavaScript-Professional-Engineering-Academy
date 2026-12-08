const bars = document.querySelector("#bars");
[40, 120, 80, 60].forEach((w) => { const d = document.createElement("div"); d.style.width = w + "px"; bars.append(d); });
const log = [];
const read = (el) => { log.push("R"); return el.offsetWidth; };
const write = (el, px) => { log.push("W"); el.style.width = px + "px"; };
function equalise(container) {
  const children = [...container.children];
  const widest = Math.max(...children.map(read));
  for (const child of children) write(child, widest);
}
equalise(bars);
console.log([...bars.children].map((c) => c.style.width).join(" "));
console.log("switches between read and write:", log.join("").replace(/(.)\1+/g, "$1").length - 1);
