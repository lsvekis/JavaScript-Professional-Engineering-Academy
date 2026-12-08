function repeat(fn, times, ms, done) {
  let i = 0;
  const id = setInterval(() => {
    i++;
    fn(i);
    if (i === times) {
      clearInterval(id);
      done();
    }
  }, ms);
}
repeat((i) => console.log("step " + i), 3, 10, () => console.log("finished"));
