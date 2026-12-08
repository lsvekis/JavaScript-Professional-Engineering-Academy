const diff = [
  "+ const data = JSON.parse(localStorage.getItem('cart'));",
  "+ el.innerHTML = `<p>${item.name}</p>`;",
  "+ // TODO: handle errors",
  "+ console.log('debug', state);",
  "+ function calc(a, b, c, d, e, f) {",
  "+ const total = items.reduce((s, i) => s + i.price * i.qty, 0);"
];
const rules = [
  [/JSON\.parse\((?!.*try)/, "unguarded JSON.parse (wrap in try/catch, validate shape)"],
  [/innerHTML\s*=.*\$\{/, "innerHTML with interpolated data (XSS risk)"],
  [/TODO/, "TODO left in code"],
  [/console\.log/, "debug logging left in"],
  [/function \w+\(([^,)]+,){4,}/, "too many parameters (pass an object)"]
];
diff.forEach((line, i) => {
  for (const [re, msg] of rules) if (re.test(line)) console.log("line " + (i + 1) + ": " + msg);
});
