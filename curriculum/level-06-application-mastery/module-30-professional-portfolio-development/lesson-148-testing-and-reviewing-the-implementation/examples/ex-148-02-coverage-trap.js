const discount = (total, code) => (code === "SAVE10" ? total * 0.9 : total);
const covered = new Set();
const tracked = (total, code) => { covered.add(code === "SAVE10" ? "branch-save" : "branch-none"); return discount(total, code); };
// a "test" that runs both branches but asserts nothing useful
tracked(100, "SAVE10"); tracked(100, "OTHER");
console.log("branches covered:", covered.size + "/2");
// a real test
const results = [[100, "SAVE10", 90], [100, "OTHER", 100], [0, "SAVE10", 0], [100, "save10", 90]];
for (const [t, c, want] of results) { const got = discount(t, c); console.log(got === want ? "✓" : "✗", t, c, "->", got, "expected", want); }
