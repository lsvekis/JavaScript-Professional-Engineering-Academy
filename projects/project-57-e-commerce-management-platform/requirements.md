# E-Commerce Management Platform: requirements

## Problem

An order is more than a total. Payment must reserve stock (and fail clearly when there is not enough), a refund must put it back, promotions must be applied the same way everywhere, and money must be exact. Working in cents, keeping promotions as strategies and making status changes go through one transition function keeps all of that correct.

## User stories

- As a shop owner, I want to know what to reorder.
- As a shop owner, I want payment to fail when an item is out of stock.
- As a manager, I want revenue and the best seller at a glance.

## Functional requirements

1. Prices are whole cents; formatting happens only in the view.
2. Low stock = stock at or below the reorder level; restocking adds units.
3. Promotions are strategies: NONE, SAVE10 (10% off), BULK (15% off lines of 5 or more), SHIPFREE (no shipping).
4. Shipping is $5.99 under $50 after discounts; tax is 13% of the discounted subtotal.
5. Orders move pending → paid → shipped → delivered; pending can be cancelled; paid and delivered orders can be refunded. Paying reserves stock, refunding a paid order returns it.
6. The sales report counts paid, shipped and delivered orders: revenue, orders per status, average order and best seller.

## Acceptance criteria

- [ ] Inventory flags Camping mug and Plant pot as low stock.
- [ ] Order o1001 totals $44.40 (subtotal $33.99, shipping $5.99, tax $4.42).
- [ ] Paying o1004 shows 'Only 4 left of Camping mug.'
- [ ] The report shows revenue $151.79 from 3 orders and best seller Gel pens (10).
