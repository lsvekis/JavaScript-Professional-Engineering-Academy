function range(start, end = start + 3, step = 1) {
  const out = [];
  for (let i = start; i < end; i += step) out.push(i);
  return out;
}
console.log(range(2));
console.log(range(0, 10, 4));
