function countdown(n) {
  const label = `T-${n}`;
  if (n === 0) return [label];
  return [label, ...countdown(n - 1)];
}
console.log(countdown(3));
