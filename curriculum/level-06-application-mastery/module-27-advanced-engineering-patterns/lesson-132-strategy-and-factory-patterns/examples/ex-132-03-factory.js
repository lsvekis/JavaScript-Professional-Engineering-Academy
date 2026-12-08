function createNotifier(config) {
  switch (config.type) {
    case "email": return { send: (msg) => "email to " + config.to + ": " + msg };
    case "sms": return { send: (msg) => "sms to " + config.phone + ": " + msg.slice(0, 20) };
    case "log": return { send: (msg) => "log: " + msg };
    default: throw new Error("No notifier for type " + config.type);
  }
}
const configs = [{ type: "email", to: "ada@example.com" }, { type: "sms", phone: "555-0100" }, { type: "log" }];
for (const c of configs) console.log(createNotifier(c).send("Your class starts in one hour"));
