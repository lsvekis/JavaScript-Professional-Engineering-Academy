function greet(name) {
  console.log("Hello, " + name);
  return "done";
}
setTimeout(() => greet("timer"), 10);
const id = setTimeout(greet("now"), 10); // runs immediately, schedules "done"
clearTimeout(id);
console.log("scheduled");
