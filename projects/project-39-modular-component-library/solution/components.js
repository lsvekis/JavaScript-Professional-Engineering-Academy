// components.js · component models. Classes with private fields that hold each component's state and announce changes through an event emitter. No page code.

// A tiny event emitter with private storage.
class Emitter {
  #handlers = new Map();
  on(type, handler) {
    if (!this.#handlers.has(type)) this.#handlers.set(type, new Set());
    this.#handlers.get(type).add(handler);
    return () => this.off(type, handler);
  }
  off(type, handler) {
    const set = this.#handlers.get(type);
    if (set) set.delete(handler);
  }
  emit(type, detail) {
    const set = this.#handlers.get(type);
    if (!set) return 0;
    for (const handler of [...set]) handler(detail);
    return set.size;
  }
}

// Which tab is selected. The index cannot be set from outside.
class TabsModel extends Emitter {
  #index;
  #count;
  constructor(count, start = 0) {
    super();
    if (!Number.isInteger(count) || count < 1) throw new RangeError("A tab list needs at least one tab");
    this.#count = count;
    this.#index = Math.min(Math.max(start, 0), count - 1);
  }
  get index() {
    return this.#index;
  }
  get count() {
    return this.#count;
  }
  select(i) {
    const next = ((i % this.#count) + this.#count) % this.#count;
    if (next === this.#index) return false;
    const previous = this.#index;
    this.#index = next;
    this.emit("change", { index: next, previous });
    return true;
  }
  next() {
    return this.select(this.#index + 1);
  }
  prev() {
    return this.select(this.#index - 1);
  }
  first() {
    return this.select(0);
  }
  last() {
    return this.select(this.#count - 1);
  }
}

// Which panels of an accordion are open.
class DisclosureGroup extends Emitter {
  #open = new Set();
  #count;
  #multiple;
  constructor(count, { multiple = false } = {}) {
    super();
    this.#count = count;
    this.#multiple = multiple;
  }
  isOpen(i) {
    return this.#open.has(i);
  }
  get openItems() {
    return [...this.#open].sort((a, b) => a - b);
  }
  toggle(i) {
    if (i < 0 || i >= this.#count) throw new RangeError("No panel " + i);
    if (this.#open.has(i)) {
      this.#open.delete(i);
      this.emit("toggle", { index: i, open: false });
      return;
    }
    if (!this.#multiple) {
      for (const other of this.openItems) {
        this.#open.delete(other);
        this.emit("toggle", { index: other, open: false });
      }
    }
    this.#open.add(i);
    this.emit("toggle", { index: i, open: true });
  }
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { Emitter, TabsModel, DisclosureGroup };
}
