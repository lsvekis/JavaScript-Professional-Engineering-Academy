const talker = { talk() { return "I am " + this.name; } };
function makeRobot(robotName) {
  return Object.assign({ name: robotName }, talker);
}
const r1 = makeRobot("R1");
const r2 = makeRobot("R2");
console.log(r1.talk());
console.log(r2.talk());
