async function step() {
  console.log("2 step starts");
  await null;
  console.log("4 step resumes");
}
setTimeout(() => console.log("5 timer"), 0);
console.log("1 script");
step();
console.log("3 script continues");
