function* range(start, end, step = 1) {
  if (step === 0) throw new RangeError("step cannot be 0");
  for (let n = start; step > 0 ? n < end : n > end; n += step) yield n;
}
console.log([...range(0, 5)]);
console.log([...range(10, 0, -3)]);
console.log([...range(2, 3, 0.5)]);
