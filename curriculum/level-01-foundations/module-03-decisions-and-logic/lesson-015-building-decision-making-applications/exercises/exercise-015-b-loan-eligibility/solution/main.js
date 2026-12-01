const MAX_LOANS = 5;
const activeLoans = 3;
const accountActive = true;
const finesOwed = 2;
const underLimit = activeLoans < MAX_LOANS;
const noFines = finesOwed === 0;
let decision = "";
if (!accountActive) {
  decision = "Account inactive";
} else if (!noFines) {
  decision = "Pay fines first";
} else if (!underLimit) {
  decision = "Loan limit reached";
} else {
  decision = "Loan approved";
}
console.log(decision);
