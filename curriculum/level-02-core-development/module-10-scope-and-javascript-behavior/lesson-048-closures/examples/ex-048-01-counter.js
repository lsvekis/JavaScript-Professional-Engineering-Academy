function makeCounter() {
  let count = 0;
  return () => ++count;
}
const likes = makeCounter();
const views = makeCounter();
likes();
likes();
views();
console.log(likes(), views());
