const delay = (ms, value) => new Promise((resolve) => setTimeout(() => resolve(value), ms));
delay(10, 5)
  .then((n) => {
    return delay(10, n * 2);
  })
  .then((n) => console.log("doubled:", n));
