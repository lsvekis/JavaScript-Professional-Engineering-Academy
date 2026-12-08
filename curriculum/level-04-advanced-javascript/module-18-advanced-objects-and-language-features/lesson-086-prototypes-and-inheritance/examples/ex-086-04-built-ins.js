const list = [3, 1, 2];
console.log(Object.getPrototypeOf(list) === Array.prototype);
console.log(Object.hasOwn(list, "map"), typeof list.map);
console.log(Object.getPrototypeOf(Array.prototype) === Object.prototype);
console.log("abc".toUpperCase === String.prototype.toUpperCase);
console.log(Object.getOwnPropertyNames(Array.prototype).includes("filter"));
