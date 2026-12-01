# Business Data Analytics Toolkit: requirements

## Problem

A small wholesaler has customers and orders in two separate lists, and one order even points to a customer who was deleted. The owner wants key figures (orders, revenue, average order value, customers), revenue by month and country, the best customers and products, a repeat-customer rate, and the ability to filter all of it by dates and country.

## User stories

- As the owner, I want revenue per month for the quarter.
- As the owner, I want my best customers and products.
- As the owner, I want the same figures for Canada in August only.

## Functional requirements

1. Total each order from its items.
2. Join orders to customers with a Map, marking missing customers as Unknown.
3. Total revenue by any grouping function (month, country).
4. Calculate the average order value.
5. Rank customers (orders and revenue) and products (revenue).
6. Calculate the repeat-customer rate.
7. Create a reusable filter from a date range and country (a closure).
8. Validate the date range.

## Acceptance criteria

- [ ] All orders: 8 orders, $825.00 revenue, $103.13 average, 5 customers.
- [ ] Aurora Cafe is the top customer with 3 orders and $420.00.
- [ ] BEAN is the top product with $360.00.
- [ ] August only: 3 orders and $349.00.
- [ ] A start date after the end date shows 'The start date must be before the end date.'
