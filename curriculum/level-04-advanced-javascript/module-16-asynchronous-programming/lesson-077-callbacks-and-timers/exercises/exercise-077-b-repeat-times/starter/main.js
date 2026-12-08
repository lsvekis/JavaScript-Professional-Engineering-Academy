// repeat(fn, times, ms, done): call fn(i) for i = 1..times, one call every ms,
// then call done() once. Use setInterval and clearInterval.
function repeat(fn, times, ms, done) {
  // TODO
}
repeat((i) => console.log("step " + i), 3, 10, () => console.log("finished"));
