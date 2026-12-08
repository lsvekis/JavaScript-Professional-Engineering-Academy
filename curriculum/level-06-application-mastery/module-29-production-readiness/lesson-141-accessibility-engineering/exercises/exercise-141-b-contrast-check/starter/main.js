// ratio(fg, bg) returns the WCAG contrast ratio of two #rrggbb colours (see the lesson example).
// grade(r, large) returns "AAA" when r >= 7 (>= 4.5 for large text), "AA" when r >= 4.5 (>= 3 for large), else "fail".
const checks = [["#595959", "#ffffff", false], ["#767676", "#ffffff", false], ["#949494", "#ffffff", true], ["#ffffff", "#2da44e", false]];
for (const [fg, bg, large] of checks) console.log(fg, bg, large ? "large" : "normal", grade(ratio(fg, bg), large));
