function createBus() {
  const handlers = new Map();
  return {
    on(name, fn) {
      if (!handlers.has(name)) handlers.set(name, new Set());
      handlers.get(name).add(fn);
      return () => handlers.get(name).delete(fn);
    },
    emit(name, payload) {
      const list = [...(handlers.get(name) || [])];
      for (const fn of list) fn(payload);
      return list.length;
    }
  };
}
const bus = createBus();
bus.on("booking:created", (b) => console.log("email:", b.member, "booked", b.cls));
bus.on("booking:created", (b) => console.log("stats: +1", b.cls));
bus.on("booking:cancelled", (b) => console.log("waitlist: offer", b.cls));
console.log("listeners:", bus.emit("booking:created", { member: "Ada", cls: "Yoga" }));
console.log("listeners:", bus.emit("booking:cancelled", { member: "Sam", cls: "Pilates" }));
console.log("listeners:", bus.emit("unknown"));
