function parse(version) {
  const [major, minor, patch] = version.split(".").map(Number);
  return { major, minor, patch };
}
function kindOfChange(from, to) {
  const a = parse(from), b = parse(to);
  if (b.major !== a.major) return "major: may break your code";
  if (b.minor !== a.minor) return "minor: new features, compatible";
  if (b.patch !== a.patch) return "patch: bug fixes";
  return "same version";
}
console.log(parse("3.2.1"));
for (const to of ["3.2.4", "3.5.0", "4.0.0", "3.2.1"]) console.log("3.2.1 -> " + to + ": " + kindOfChange("3.2.1", to));
