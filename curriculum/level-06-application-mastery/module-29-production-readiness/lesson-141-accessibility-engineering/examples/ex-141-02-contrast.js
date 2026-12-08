function luminance(hex) {
  const [r, g, b] = [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16) / 255)
    .map((c) => (c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4));
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
}
function contrast(a, b) {
  const [hi, lo] = [luminance(a), luminance(b)].sort((x, y) => y - x);
  return (hi + 0.05) / (lo + 0.05);
}
const pairs = [["#1f2328", "#ffffff"], ["#8b949e", "#ffffff"], ["#0969da", "#ffffff"], ["#ffffff", "#ffd33d"]];
for (const [fg, bg] of pairs) {
  const r = contrast(fg, bg);
  console.log(fg, "on", bg, r.toFixed(2) + ":1", r >= 4.5 ? "AA pass" : "AA fail");
}
