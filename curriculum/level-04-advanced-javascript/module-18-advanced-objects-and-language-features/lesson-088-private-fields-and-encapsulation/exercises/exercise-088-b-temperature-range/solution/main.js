class Thermostat {
  #target = 20;
  get target() { return this.#target; }
  set target(v) {
    if (!Number.isInteger(v) || v < 10 || v > 30) throw new RangeError("Target must be 10 to 30");
    this.#target = v;
  }
  up() { this.#target = Math.min(30, this.#target + 1); }
  down() { this.#target = Math.max(10, this.#target - 1); }
}
const t = new Thermostat();
t.target = 29; t.up(); t.up();
console.log(t.target);
try { t.target = 5; } catch (e) { console.log(e.message); }
console.log(t.target);
