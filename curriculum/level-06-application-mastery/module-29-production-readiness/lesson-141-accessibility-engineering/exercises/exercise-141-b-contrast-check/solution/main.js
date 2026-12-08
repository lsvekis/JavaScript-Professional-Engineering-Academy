function lum(hex) {
  const [r, g, b] = [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16) / 255).map((c) => (c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4));
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
}
function ratio(fg, bg) { const [a, b] = [lum(fg), lum(bg)].sort((x, y) => y - x); return (a + 0.05) / (b + 0.05); }
function grade(r, large) {
  const [aaa, aa] = large ? [4.5, 3] : [7, 4.5];
  return r >= aaa ? "AAA" : r >= aa ? "AA" : "fail";
}
const checks = [["#595959", "#ffffff", false], ["#767676", "#ffffff", false], ["#949494", "#ffffff", true], ["#ffffff", "#2da44e", false]];
for (const [fg, bg, large] of checks) console.log(fg, bg, large ? "large" : "normal", grade(ratio(fg, bg), large));
