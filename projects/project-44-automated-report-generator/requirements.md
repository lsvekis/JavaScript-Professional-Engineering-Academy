# Automated Report Generator: requirements

## Problem

Someone builds the same spreadsheet summary by hand every month. A script can do it in a second and never mistype a number, as long as the totals are right (money needs rounding), the Markdown is valid, the configuration lives outside the code and a month with no data is reported instead of producing an empty file.

## User stories

- As a manager, I want the monthly summary in my inbox without anyone building it.
- As an operator, I want to change the title without editing code.
- As a reader, I want to see at once whether we did better than last month.

## Functional requirements

1. Filter sales by month (YYYY-MM) and total units and revenue by any key, highest revenue first, rounded to cents.
2. Format money as $1,234.50 and build Markdown tables with right-aligned number columns.
3. The report has a title, total revenue, sales and units, a comparison with the previous month (up/down n%), a region table and the top 3 products.
4. generate --month YYYY-MM [--data file] writes reports/<month>-sales.md, creating the folder; the title comes from REPORT_TITLE or defaults to 'Sales report'.
5. months lists the months in the data; a month without sales or a bad month format is an error with exit code 1.

## Acceptance criteria

- [ ] generate --month 2026-03 prints 'Wrote reports/2026-03-sales.md (19 lines)'.
- [ ] The report says 'Total revenue $380.94 from 6 sales (49 units). Revenue is up 218% on February 2026.'
- [ ] generate --month 2026-04 prints 'No sales in 2026-04.'
