console.log("A sync");
setTimeout(() => console.log("E timeout"), 0);
queueMicrotask(() => console.log("C microtask"));
Promise.resolve().then(() => console.log("D then"));
console.log("B sync");
