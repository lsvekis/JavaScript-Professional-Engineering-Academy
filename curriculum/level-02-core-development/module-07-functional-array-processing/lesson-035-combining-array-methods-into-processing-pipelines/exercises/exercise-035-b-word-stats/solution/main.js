const text = "the quick brown fox jumps over the lazy dog";
const long = text
  .split(" ")
  .filter((w) => w.length > 3)
  .map((w) => w.toUpperCase());
console.log(long.join(" "));
console.log(long.length);
