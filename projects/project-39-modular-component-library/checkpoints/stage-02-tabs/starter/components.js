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
  // TODO (stage 2): extends Emitter; private #index and #count; RangeError for count < 1; index/count getters; select(i) wraps, emits 'change' only on a real change and returns true/false; next, prev, first, last
}

// Which panels of an accordion are open.
class DisclosureGroup extends Emitter {
  // TODO (stage 3): extends Emitter; private #open Set, #count, #multiple; toggle(i) closes the others in single mode, emits 'toggle' { index, open } for every change; isOpen(i); openItems sorted
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { Emitter, TabsModel, DisclosureGroup };
}
