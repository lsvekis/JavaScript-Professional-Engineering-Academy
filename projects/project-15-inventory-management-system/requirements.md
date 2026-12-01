# Inventory Management System: requirements

## Problem

A small tea shop counts stock by hand. The owner wants to record sales and deliveries, never go below zero, see which items need reordering and what the stock is worth. Every change must produce a new snapshot so history can be kept.

## User stories

- As the owner, I want to record selling 3 mugs.
- As the owner, I want a list of what to reorder and how many.
- As a developer, I want every change to return a new snapshot.

## Functional requirements

1. Find an item by SKU.
2. Adjust an item's quantity, refusing changes that would go below zero or name an unknown SKU.
3. Value the stock (quantity × cost), rounded to cents.
4. List items at or below their reorder level and build a reorder list.
5. Receive a shipment of several SKUs at once.
6. Never change the existing array or item objects.

## Acceptance criteria

- [ ] Stock value is $352.00.
- [ ] Black tea and the glass teapot are low and appear on the reorder list.
- [ ] Selling 5 teapots is refused with 'Only 2 in stock.'
- [ ] Receiving 30 black tea and 6 teapots clears the reorder list.
