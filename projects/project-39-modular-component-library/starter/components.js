// components.js · component models. Classes with private fields that hold each component's state and announce changes through an event emitter. No page code.

// A tiny event emitter with private storage.
class Emitter {
  // TODO (stage 1): a private #handlers Map of type → Set; on adds and returns () => this.off(type, handler); off removes; emit calls each handler with detail and returns the count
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
