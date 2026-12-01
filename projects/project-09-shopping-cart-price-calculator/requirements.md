# Shopping Cart Price Calculator: requirements

## Problem

Online shops must calculate totals correctly every time: quantities change, discount codes are typed wrongly, customers reload the page, and one rounding mistake costs money. This project builds that cart step by step, keeping every stage as its own working version.

## User stories

- As a shopper, I want to add products and see the total update immediately, so I know what I will pay.
- As a shopper, I want to change a quantity or remove a product, so the cart matches what I need.
- As a shopper, I want to apply a discount code and be told clearly if it is not valid.
- As a shopper, I want my cart to still be there if I reload the page.
- As a developer, I want the price logic separate from the page and covered by tests, so I can change it safely.

## Functional requirements

1. Products A (25), B (40) and C (15) are editable data, not hard-coded in the logic.
2. Users can add products, remove lines and change quantities.
3. The discount code SAVE10 gives 10% off the subtotal; other codes are rejected with a message.
4. Tax of 10% is charged on the discounted amount.
5. Every amount is rounded to cents and shown as $0.00.
6. Quantities must be whole numbers from 0 to 99; 0 removes the line.
7. The cart and discount code survive a page reload.
8. Product names and other data are rendered as text, never as HTML.
9. All logic is covered by automated tests, including boundary cases.

## Acceptance criteria

- [ ] Given 2 × Product A and 1 × Product B with SAVE10, the page shows subtotal $90.00, discount $9.00, tax $8.10 and total $89.10.
- [ ] Typing abc as a quantity shows 'Enter a whole number.' and leaves the cart unchanged.
- [ ] After a reload, the same cart lines and discount code are restored.
- [ ] A product name containing HTML is displayed as text.
