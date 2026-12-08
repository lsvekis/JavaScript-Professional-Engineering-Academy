const ALLOWED = new Set(["B", "I", "EM", "STRONG", "P", "BR"]);
function sanitise(html) {
  const doc = new DOMParser().parseFromString(html, "text/html");
  const clean = (node) => {
    for (const child of [...node.childNodes]) {
      if (child.nodeType === Node.ELEMENT_NODE) {
        if (!ALLOWED.has(child.tagName)) { child.replaceWith(document.createTextNode(child.textContent)); continue; }
        for (const attr of [...child.attributes]) child.removeAttribute(attr.name);
        clean(child);
      } else if (child.nodeType !== Node.TEXT_NODE) child.remove();
    }
  };
  clean(doc.body);
  return doc.body.innerHTML;
}
const out = sanitise('<p onclick="steal()">Hello <b>world</b><img src=x onerror=alert(1)><script>bad()</script></p>');
document.querySelector("#out").innerHTML = out;
console.log(out);
