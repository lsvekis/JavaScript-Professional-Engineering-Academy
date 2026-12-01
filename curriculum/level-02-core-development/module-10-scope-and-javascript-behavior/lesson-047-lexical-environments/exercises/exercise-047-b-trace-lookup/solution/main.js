const level = "global";
function a() {
  const level = "a";
  return b();
}
function b() {
  return level;
}
const result = a();
console.log(result);
