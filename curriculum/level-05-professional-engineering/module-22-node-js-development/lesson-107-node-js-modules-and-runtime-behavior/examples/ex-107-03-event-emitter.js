// In Node.js: import { EventEmitter } from "node:events";
class EventEmitter {
  #listeners = new Map();
  on(name, fn) { (this.#listeners.get(name) || this.#listeners.set(name, []).get(name)).push(fn); return this; }
  once(name, fn) { const wrap = (...a) => { this.off(name, wrap); fn(...a); }; return this.on(name, wrap); }
  off(name, fn) { this.#listeners.set(name, (this.#listeners.get(name) || []).filter((f) => f !== fn)); return this; }
  emit(name, ...args) { const list = [...(this.#listeners.get(name) || [])]; list.forEach((f) => f(...args)); return list.length > 0; }
}
const job = new EventEmitter();
job.on("progress", (p) => console.log("progress", p + "%"));
job.once("done", () => console.log("done (once)"));
job.emit("progress", 50);
job.emit("done");
console.log("second done had listeners?", job.emit("done"));
