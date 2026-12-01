# Personal Finance Toolkit: requirements

## Problem

Someone planning their finances wants three answers in one place: how savings grow with interest, what a loan costs each month, and how long it takes to pay off a balance with a fixed payment. The toolkit must refuse impossible input and must never loop forever when a payment is too small. All results are estimates for learning, not financial advice.

## User stories

- As a saver, I want to see what $5,000 becomes in 10 years at 4%.
- As a borrower, I want the monthly payment for a $20,000 loan over 60 months.
- As someone with a card balance, I want to know how long $150 a month takes, or that it never finishes.

## Functional requirements

1. Calculate simple interest and a compound balance (interest added a number of times per year).
2. Calculate a fixed monthly loan payment and the total interest paid.
3. Count the months to pay off a balance with a fixed payment, and detect payments too small to ever finish.
4. Count the months to reach a savings goal with monthly deposits and interest.
5. Print the first months of a loan schedule.
6. Reject empty, non-numeric or negative amounts and rates above 100%.

## Acceptance criteria

- [ ] $5,000 at 4% compounded monthly for 10 years grows to $7,454.16.
- [ ] $20,000 at 6% over 60 months costs $386.66 a month and $3,199.60 of interest.
- [ ] A $3,000 balance at 19.99% with $150 a month takes 25 months.
- [ ] A $3,000 balance at 19.99% with $40 a month shows 'The payment does not cover the interest.'
