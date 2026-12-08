class Account {
  constructor(owner) { this.owner = owner; this.balance = 0; }
  deposit(amount) { this.balance += amount; return this; }
}
const acc = new Account("Ben");
acc.deposit(50);
console.log(acc.owner + ": " + acc.balance);
