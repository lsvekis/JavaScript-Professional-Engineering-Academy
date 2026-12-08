const pageUrl = "https://example.github.io/shiftmate/";
const script = "./main.js";
console.log(new URL(script, pageUrl).href);
