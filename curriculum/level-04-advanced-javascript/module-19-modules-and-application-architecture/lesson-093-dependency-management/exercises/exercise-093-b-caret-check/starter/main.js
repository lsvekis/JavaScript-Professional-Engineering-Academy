// satisfies(version, range) for ranges "^x.y.z", "~x.y.z" and exact "x.y.z".
// ^ : same major, and not lower than the base (for major 0: same minor too)
// ~ : same major and minor, not lower than the base
console.log(["2.4.0", "2.9.9", "3.0.0", "2.3.9"].map((v) => satisfies(v, "^2.4.0")));
console.log(["2.4.7", "2.5.0"].map((v) => satisfies(v, "~2.4.1")));
console.log(satisfies("0.3.5", "^0.3.1"), satisfies("0.4.0", "^0.3.1"), satisfies("1.0.0", "1.0.0"));
