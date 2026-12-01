const queue = ["Ada", "Grace"];
queue.unshift("Linus");
console.log(queue);
const served = queue.shift();
console.log("Serving", served, "next:", queue[0]);
