class Account {
  constructor(owner) { this.owner = owner; this.balance = 0; }
  deposit(amount) { this.balance += amount; return this; }
}
const acc = new Account("Ben");
const deposit = acc.deposit;
try {
  deposit(50);
} catch (e) {
  console.log(e.name);
}
console.log(acc.owner + ": " + acc.balance);
