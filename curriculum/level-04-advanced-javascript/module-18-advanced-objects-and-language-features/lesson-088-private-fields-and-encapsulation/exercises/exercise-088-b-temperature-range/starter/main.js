// class Thermostat: private #target (default 20).
// get target, set target(v): only whole numbers 10..30 are accepted;
// anything else throws RangeError("Target must be 10 to 30").
// up() and down() change the target by 1 but never leave the range (no error).
const t = new Thermostat();
t.target = 29; t.up(); t.up();
console.log(t.target);
try { t.target = 5; } catch (e) { console.log(e.message); }
console.log(t.target);
