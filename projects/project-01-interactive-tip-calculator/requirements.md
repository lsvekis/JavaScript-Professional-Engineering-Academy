# Interactive Tip Calculator: requirements

## Problem

Friends splitting a restaurant bill want the tip, the total and each person's share, and nobody wants to pay a cent too little or too much. Typing mistakes such as an empty field or 2.5 people must be caught with a clear message.

## User stories

- As a diner, I want to enter the bill, tip and number of people and see what each person pays.
- As a diner, I want to be told which field is wrong if I make a typing mistake.
- As a developer, I want the calculations covered by tests so I can change them safely.

## Functional requirements

1. Calculate the tip for a bill and a tip percentage, rounded to cents.
2. Show the bill plus tip as the total.
3. Split the total between 1 and 50 people, rounding each share up to the next cent.
4. Reject an empty, non-numeric, zero or negative bill, and bills over 100,000.
5. Reject tips outside 0–100% and people counts that are not whole numbers from 1 to 50.
6. Show every error next to its field, announced to screen readers.
7. Keep the logic in pure functions that can be tested without the page.

## Acceptance criteria

- [ ] Bill 80, tip 15%, 2 people shows Tip $12.00, Total $92.00, Per person $46.00.
- [ ] Bill 100, tip 0%, 3 people shows $33.34 per person.
- [ ] Bill 'ten' shows 'Enter a bill amount greater than 0.' next to the bill field.
