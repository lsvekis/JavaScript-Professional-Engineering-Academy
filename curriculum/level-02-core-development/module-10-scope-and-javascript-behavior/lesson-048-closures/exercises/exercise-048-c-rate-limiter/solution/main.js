function createLimiter(max) {
  let used = 0;
  return {
    try() {
      if (used >= max) return "locked";
      used += 1;
      return "ok";
    },
    remaining: () => max - used
  };
}
const limiter = createLimiter(2);
console.log(limiter.try());
console.log(limiter.try());
console.log(limiter.try());
console.log(limiter.remaining());
