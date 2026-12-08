setTimeout(() => console.log("timer"), 0);
Promise.resolve()
  .then(() => {
    console.log("then 1");
    queueMicrotask(() => console.log("microtask from then 1"));
  })
  .then(() => console.log("then 2"));
