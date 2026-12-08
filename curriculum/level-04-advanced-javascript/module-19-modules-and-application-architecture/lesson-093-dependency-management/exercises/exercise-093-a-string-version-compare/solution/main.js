const versions = ["1.9.0", "1.10.0", "1.2.5"];
const byVersion = (a, b) => {
  const x = a.split(".").map(Number), y = b.split(".").map(Number);
  return x[0] - y[0] || x[1] - y[1] || x[2] - y[2];
};
const newest = [...versions].sort(byVersion).at(-1);
console.log("newest: " + newest);
