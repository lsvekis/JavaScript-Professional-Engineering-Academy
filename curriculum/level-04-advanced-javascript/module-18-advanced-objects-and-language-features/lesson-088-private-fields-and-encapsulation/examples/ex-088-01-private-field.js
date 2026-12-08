class BankAccount {
  #balance = 0;
  constructor(owner) { this.owner = owner; }
  deposit(amount) {
    if (amount <= 0) throw new RangeError("Deposit must be positive");
    this.#balance += amount;
  }
  withdraw(amount) {
    if (amount > this.#balance) throw new RangeError("Insufficient funds");
    this.#balance -= amount;
  }
  get balance() { return this.#balance; }
}
const acc = new BankAccount("Cy");
acc.deposit(100);
acc.withdraw(30);
console.log(acc.balance);
try { acc.withdraw(500); } catch (e) { console.log(e.message); }
console.log(Object.keys(acc), JSON.stringify(acc));
