# Interactive Shopping Cart: requirements

## Problem

A small stationery shop needs a cart page. Prices must add up exactly, quantities have limits, discount codes have conditions, shipping is free above a threshold, and the cart must survive a page reload.

## User stories

- As a shopper, I want to see my total change as I edit quantities.
- As a shopper, I want to know why a code did not work.
- As a shopper, I want my cart kept if I close the tab.

## Functional requirements

1. Store prices in cents and format them as $0.00 only for display.
2. The cart is an array of { id, qty }; lines join it with the product list.
3. Add a product (quantity at most 10), change a quantity (0 removes the line), remove a line.
4. Codes: SAVE10 is 10% off; FIVEOFF is $5.00 off a subtotal of at least $20.00. Codes ignore spaces and capitals.
5. Shipping is $3.99, free when the total after discount is $30.00 or more, and $0 for an empty cart.
6. Announce additions, show code messages accessibly and save the cart.

## Acceptance criteria

- [ ] The cart starts with 2 Notebooks and 1 Sticky notes: subtotal $10.99.
- [ ] Adding the Desk lamp gives $35.98.
- [ ] FIVEOFF on $24.99 gives $5.00 off and a total of $23.98.
- [ ] An unknown code shows 'That code is not valid.'
