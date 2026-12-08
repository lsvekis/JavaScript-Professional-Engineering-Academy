const talker = { talk() { return "I am " + name; } };
let name = "";
function makeRobot(robotName) {
  name = robotName;
  return Object.assign({ name: robotName }, talker);
}
const r1 = makeRobot("R1");
const r2 = makeRobot("R2");
console.log(r1.talk());
console.log(r2.talk());
