// createBus(schema): schema maps event names to an array of required payload keys.
//   on(name, fn): throws Error("Unknown event: <name>") for names not in schema; returns unsubscribe.
//   emit(name, payload): throws Error("Unknown event: <name>") for unknown names;
//     throws Error("<name> needs <key>") for the first missing key;
//     calls every listener; a listener that throws does not stop the others;
//     returns { delivered: <listeners that finished>, failed: <listeners that threw> }.
const bus = createBus({ "booking:created": ["member", "cls"], "booking:cancelled": ["member"] });
bus.on("booking:created", (p) => console.log("email", p.member));
bus.on("booking:created", () => { throw new Error("stats offline"); });
console.log(bus.emit("booking:created", { member: "Ada", cls: "Yoga" }));
try { bus.emit("booking:created", { member: "Sam" }); } catch (e) { console.log(e.message); }
try { bus.on("booking:moved", () => {}); } catch (e) { console.log(e.message); }
