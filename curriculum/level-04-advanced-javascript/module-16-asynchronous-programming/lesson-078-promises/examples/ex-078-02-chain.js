const delay = (ms, value) => new Promise((resolve) => setTimeout(() => resolve(value), ms));
delay(10, 4)
  .then((n) => n * 10)
  .then((n) => delay(10, n + 2))
  .then((n) => {
    if (n > 40) throw new Error("Too big: " + n);
    return n;
  })
  .then((n) => console.log("result", n))
  .catch((err) => console.log("caught", err.message))
  .finally(() => console.log("chain finished"));
