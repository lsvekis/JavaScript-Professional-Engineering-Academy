let status = "pending";
Promise.resolve("ok").then((value) => {
  status = value;
});
console.log("status:", status);
