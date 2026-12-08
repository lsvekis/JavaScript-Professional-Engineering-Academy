// findSinks(source) returns an array of "line N: <sink>" for each line that uses one of:
//   innerHTML =, outerHTML =, insertAdjacentHTML(, document.write(, eval(, new Function(, setTimeout("  (a string argument)
// Lines that are comments (trimmed line starts with //) are ignored. Use the sink names exactly as listed (without "(" or " =").
const code = [
  "const el = document.querySelector('#out');",
  "el.innerHTML = userInput;",
  "// el.innerHTML = old code",
  "el.textContent = userInput;",
  "setTimeout(\"update()\", 100);",
  "setTimeout(update, 100);",
  "list.insertAdjacentHTML('beforeend', row);"
].join("\n");
for (const hit of findSinks(code)) console.log(hit);
