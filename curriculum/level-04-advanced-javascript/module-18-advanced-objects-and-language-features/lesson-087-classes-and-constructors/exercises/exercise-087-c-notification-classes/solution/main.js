class Notification {
  constructor(title) { this.title = title; }
  get level() { return "info"; }
  format() { return "[" + this.level + "] " + this.title; }
}
class Warning extends Notification {
  get level() { return "warning"; }
}
class Alert extends Warning {
  constructor(title, code) { super(title); this.code = code; }
  format() { return super.format() + " (code " + this.code + ")"; }
}
for (const n of [new Notification("Saved"), new Warning("Low disk"), new Alert("Server down", 503)]) console.log(n.format());
