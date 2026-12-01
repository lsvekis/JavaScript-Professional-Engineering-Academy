const value = {
  when: new Date("2027-01-02T03:04:05Z"),
  missing: undefined,
  score: NaN,
  tags: new Set(["a"]),
  greet() {}
};
const text = JSON.stringify(value);
console.log(text);
console.log(typeof JSON.parse(text).when);
