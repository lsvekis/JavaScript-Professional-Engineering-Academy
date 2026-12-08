# Tested Shopping Cart Service: requirements

## Problem

Shopping carts are where small mistakes cost real money: floating-point totals, expired codes that still work, discounts larger than the order, quantities beyond the stock. The way to be sure is tests, and tests need control: money as integers, the catalog passed in so it can be faked and counted, and the date passed in so expiry can be tested today.

## User stories

- As a shopper, I want totals that are always right to the cent.
- As a marketer, I want codes to stop working when they expire.
- As a developer, I want to test the cart without a real database or today's date.

## Functional requirements

1. All money is integer cents; format as $12.50.
2. Codes: SAVE10 (10% off, expires 2026-12-31), FIVEOFF ($5 off orders of $20 or more), FREESHIP (shipping free); unknown and expired codes give clear messages; a discount never exceeds the subtotal.
3. Shipping is $4.99 below $50 and free from $50.
4. Tax is 13% of the discounted subtotal, rounded to the nearest cent.
5. Adding checks the catalog: unknown product, quantity 1–20, not more than the stock.
6. Commands: products, add <id> <qty>, remove <id>, show, checkout [--code CODE] [--date YYYY-MM-DD].

## Acceptance criteria

- [ ] 2 desk lamps and 3 notebooks show a subtotal of $63.48 and free shipping.
- [ ] checkout --code SAVE10 --date 2027-01-05 prints 'Code SAVE10 expired on 2026-12-31.'
- [ ] A fake catalog proves the cart looks each product up once per add.
