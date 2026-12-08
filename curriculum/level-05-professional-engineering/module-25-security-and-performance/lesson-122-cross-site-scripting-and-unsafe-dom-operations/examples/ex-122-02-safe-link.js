function safeHref(input) {
  try {
    const url = new URL(input, "https://example.com");
    return ["https:", "http:"].includes(url.protocol) ? url.href : null;
  } catch { return null; }
}
const list = document.querySelector("#links");
for (const input of ["https://ada.example/blog", "javascript:alert(1)", "  JavaScript:alert(1)", "/about", "data:text/html,<b>x</b>"]) {
  const li = document.createElement("li");
  const href = safeHref(input);
  if (href) { const a = document.createElement("a"); a.href = href; a.textContent = input.trim(); a.rel = "noopener noreferrer"; li.append(a); }
  else li.textContent = "blocked: " + input.trim();
  list.append(li);
}
for (const li of list.children) console.log(li.querySelector("a") ? "link -> " + li.querySelector("a").getAttribute("href") : li.textContent);
