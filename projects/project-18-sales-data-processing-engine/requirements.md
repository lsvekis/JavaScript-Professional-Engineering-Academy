# Sales Data Processing Engine: requirements

## Problem

A sales manager exports a CSV file every month and pastes it into a spreadsheet to build the same summaries by hand. They want a tool that reads the CSV text, totals revenue by region, rep or product, ranks the totals and shows how revenue changed from month to month.

## User stories

- As a manager, I want revenue by region in one click.
- As a manager, I want to paste next month's export and get the same report.
- As a manager, I want to know whether sales are growing.

## Functional requirements

1. Parse CSV text with a header row into objects, converting units and unitPrice to numbers and skipping blank lines.
2. Calculate each row's revenue (units × unit price, rounded to cents).
3. List the distinct values of a column.
4. Total revenue by any column and rank the totals.
5. Total revenue by month and calculate the percentage change from the previous month.
6. Report rows that cannot be read.

## Acceptance criteria

- [ ] Total revenue is $466.41 from 8 rows.
- [ ] By region: North $196.44, East $156.00, South $113.97.
- [ ] August grew 12.8% and September 14.3%.
