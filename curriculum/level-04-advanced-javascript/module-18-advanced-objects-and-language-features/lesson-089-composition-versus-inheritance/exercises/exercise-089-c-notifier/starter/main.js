// Channels are objects with send(message) returning a string:
//   emailChannel -> "email: <message>", smsChannel -> "sms: <message>" (only the first 20 characters of the message)
// class Notifier(channels): notify(message) returns the array of results from every channel.
//   addChannel(channel) adds one more; it returns this.
const n = new Notifier([emailChannel]);
console.log(n.notify("Your order shipped"));
n.addChannel(smsChannel);
console.log(n.notify("Your order is out for delivery today"));
