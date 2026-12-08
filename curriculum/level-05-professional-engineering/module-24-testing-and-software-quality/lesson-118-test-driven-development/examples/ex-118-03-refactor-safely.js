const { assert } = academy;
function gradeOld(score) {
  if (score >= 90) { return "A"; } else { if (score >= 80) { return "B"; } else { if (score >= 70) { return "C"; } else { return "F"; } } }
}
const bands = [[90, "A"], [80, "B"], [70, "C"]];
const gradeNew = (score) => (bands.find(([min]) => score >= min) || [0, "F"])[1];
async function check(name, grade) {
  const t = academy.tests({ quiet: true });
  for (const [s, g] of [[95, "A"], [90, "A"], [89, "B"], [80, "B"], [79.5, "C"], [70, "C"], [69, "F"], [0, "F"]]) t.test(s + " -> " + g, () => assert.equal(grade(s), g));
  const r = await t.run();
  console.log(name, r.passed + "/" + (r.passed + r.failed));
}
(async () => { await check("before refactor", gradeOld); await check("after refactor ", gradeNew); })();
