function getCart(cb) { setTimeout(() => cb(null, [{ price: 20 }, { price: 15 }]), 10); }
function total(cart, cb) { setTimeout(() => cb(null, cart.reduce((s, i) => s + i.price, 0)), 10); }
function pay(amount, cb) { setTimeout(() => (amount > 30 ? cb(new Error("Card limit is $30")) : cb(null, "paid $" + amount)), 10); }
function checkout(done) {
  getCart((err, cart) => {
    if (err) return done(err);
    total(cart, (err2, amount) => {
      if (err2) return done(err2);
      pay(amount, (err3, receipt) => {
        if (err3) return done(err3);
        done(null, receipt);
      });
    });
  });
}
checkout((err, receipt) => console.log(err ? "Failed: " + err.message : "Receipt: " + receipt));
