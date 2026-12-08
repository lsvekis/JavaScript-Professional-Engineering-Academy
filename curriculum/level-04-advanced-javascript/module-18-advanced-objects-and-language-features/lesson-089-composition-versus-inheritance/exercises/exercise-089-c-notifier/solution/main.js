const emailChannel = { send: (m) => "email: " + m };
const smsChannel = { send: (m) => "sms: " + m.slice(0, 20) };
class Notifier {
  #channels;
  constructor(channels = []) { this.#channels = [...channels]; }
  addChannel(channel) { this.#channels.push(channel); return this; }
  notify(message) { return this.#channels.map((c) => c.send(message)); }
}
const n = new Notifier([emailChannel]);
console.log(n.notify("Your order shipped"));
n.addChannel(smsChannel);
console.log(n.notify("Your order is out for delivery today"));
