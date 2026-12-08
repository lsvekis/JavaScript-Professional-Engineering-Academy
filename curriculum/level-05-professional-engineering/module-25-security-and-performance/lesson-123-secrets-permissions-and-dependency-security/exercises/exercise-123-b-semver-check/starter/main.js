// compare(a, b) compares "MAJOR.MINOR.PATCH" strings numerically: negative, 0 or positive.
// isVulnerable(installed, advisory) where advisory = { introduced: "x.y.z", fixed: "x.y.z" }
//   is true when introduced <= installed < fixed.
const advisory = { introduced: "4.0.0", fixed: "4.17.21" };
for (const v of ["3.10.1", "4.0.0", "4.17.20", "4.17.21", "4.18.0"]) console.log(v, isVulnerable(v, advisory));
