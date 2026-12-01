# Product Catalogue Explorer: requirements

## Problem

An online shop's catalogue is hard to browse: visitors want to pick a category, set a maximum price, hide out-of-stock items, search by name and sort, all at once. The shop also wants quick statistics for the current selection.

## User stories

- As a shopper, I want outdoor items under $50 that are in stock.
- As a shopper, I want the best-rated items first.
- As the shop owner, I want the average price of what is shown.

## Functional requirements

1. Filter by category ('all' keeps everything), maximum price and stock.
2. Search names, ignoring capitals.
3. Sort by price (both ways), name or rating without changing the data.
4. Combine every option in one applyFilters pipeline with defaults for missing options.
5. Count products per category and calculate min, max and average price.

## Acceptance criteria

- [ ] Outdoor, max $50, in stock only shows Water Bottle.
- [ ] Sorting by rating puts Wool Blanket first.
- [ ] The summary for all products shows 8 products from $12 to $249, average $64.88.
