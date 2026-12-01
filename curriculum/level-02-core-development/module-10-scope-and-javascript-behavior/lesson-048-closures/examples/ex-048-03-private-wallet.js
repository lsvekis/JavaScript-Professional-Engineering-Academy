function createWallet(start) {
  let balance = start;
  return {
    spend(amount) {
      if (amount > balance) return "Insufficient funds";
      balance -= amount;
      return `Spent ${amount}`;
    },
    getBalance: () => balance
  };
}
const wallet = createWallet(20);
console.log(wallet.spend(15));
console.log(wallet.spend(10));
console.log(wallet.getBalance(), wallet.balance);
