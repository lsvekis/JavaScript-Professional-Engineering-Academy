let status = "pending";
await Promise.resolve("ok").then((value) => {
  status = value;
});
console.log("status:", status);
