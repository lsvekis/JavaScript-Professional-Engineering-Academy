// Provided: each step calls back with (error, result) after a short delay.
function getCart(cb) { setTimeout(() => cb(null, [{ price: 20 }, { price: 15 }]), 10); }
function total(cart, cb) { setTimeout(() => cb(null, cart.reduce((s, i) => s + i.price, 0)), 10); }
function pay(amount, cb) { setTimeout(() => (amount > 30 ? cb(new Error("Card limit is $30")) : cb(null, "paid $" + amount)), 10); }
// Write checkout(done): getCart -> total -> pay, calling done(error) or done(null, receipt).
// Then call checkout and print "Receipt: ..." or "Failed: <message>".
