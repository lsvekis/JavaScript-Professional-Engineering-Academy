function createBus(schema) {
  const handlers = new Map();
  const known = (name) => { if (!Object.hasOwn(schema, name)) throw new Error("Unknown event: " + name); };
  return {
    on(name, fn) {
      known(name);
      if (!handlers.has(name)) handlers.set(name, new Set());
      handlers.get(name).add(fn);
      return () => handlers.get(name).delete(fn);
    },
    emit(name, payload = {}) {
      known(name);
      const missing = schema[name].find((k) => !(k in payload));
      if (missing) throw new Error(name + " needs " + missing);
      let delivered = 0, failed = 0;
      for (const fn of [...(handlers.get(name) || [])]) {
        try { fn(payload); delivered++; } catch { failed++; }
      }
      return { delivered, failed };
    }
  };
}
const bus = createBus({ "booking:created": ["member", "cls"], "booking:cancelled": ["member"] });
bus.on("booking:created", (p) => console.log("email", p.member));
bus.on("booking:created", () => { throw new Error("stats offline"); });
console.log(bus.emit("booking:created", { member: "Ada", cls: "Yoga" }));
try { bus.emit("booking:created", { member: "Sam" }); } catch (e) { console.log(e.message); }
try { bus.on("booking:moved", () => {}); } catch (e) { console.log(e.message); }
