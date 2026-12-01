const tipAmount = (bill, percent) => bill * percent / 100;
const perPerson = (bill, percent, people) => (bill + tipAmount(bill, percent)) / people;
console.log(perPerson(60, 15, 3).toFixed(2));
