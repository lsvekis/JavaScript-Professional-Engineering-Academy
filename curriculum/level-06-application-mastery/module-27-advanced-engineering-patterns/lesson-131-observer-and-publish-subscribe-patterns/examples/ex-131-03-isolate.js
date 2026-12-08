const listeners = [
  () => console.log("schedule updated"),
  () => { throw new Error("email server down"); },
  () => console.log("stats updated")
];
function notify() {
  const errors = [];
  for (const fn of listeners) {
    try { fn(); } catch (e) { errors.push(e.message); }
  }
  return errors;
}
console.log("errors:", notify());
