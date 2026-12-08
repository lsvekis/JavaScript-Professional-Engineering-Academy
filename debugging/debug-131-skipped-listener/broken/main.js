const listeners = [];
const on = (fn) => { listeners.push(fn); return () => listeners.splice(listeners.indexOf(fn), 1); };
const emit = (msg) => { for (let i = 0; i < listeners.length; i++) listeners[i](msg); };
const off = on((m) => { off(); console.log("once: " + m); });
on((m) => console.log("log: " + m));
on((m) => console.log("stats: " + m));
emit("first");
emit("second");
