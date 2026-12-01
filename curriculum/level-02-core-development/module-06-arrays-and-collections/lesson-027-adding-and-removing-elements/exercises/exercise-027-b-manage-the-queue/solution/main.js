const queue = ["T1", "T2"];
queue.push("T3", "T4");
const served = [];
served.push(queue.shift());
served.push(queue.shift());
console.log("Served:", served.join(", "));
console.log("Waiting:", queue.join(", "));
