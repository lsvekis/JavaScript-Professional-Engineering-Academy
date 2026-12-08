# CSV and JSON Data Converter: requirements

## Problem

Spreadsheets export CSV, programs want JSON, and the conversion looks trivial until a name contains a comma or a note spans two lines. Splitting on commas breaks real data. This tool parses CSV character by character, infers types carefully and reports exactly which row is wrong.

## User stories

- As an analyst, I want to turn a spreadsheet export into JSON for a script.
- As a developer, I want to know which row of a CSV is broken.
- As a user, I want codes like 007 kept as text.

## Functional requirements

1. Parse CSV with quoted fields, "" for a quote, commas and line breaks inside quotes, and \r\n line endings.
2. The first row is the header; a row with a different number of values throws 'Row n has x values but the header has y.'
3. Write CSV, quoting fields that contain a comma, quote or line break.
4. Infer types: empty → null, true/false → booleans, plain decimal numbers → numbers (but not 007 or 1e3), everything else stays text.
5. convert <in> <out> [--pretty] picks the direction from the extensions; preview <file.csv> shows the column types.
6. Clear errors for missing files, unsupported extensions and JSON that is not an array of objects.

## Acceptance criteria

- [ ] convert people.csv people.json prints 'Converted 3 rows: people.csv → people.json'.
- [ ] "Lee, Ana" stays one field.
- [ ] A short row prints 'Row 3 has 2 values but the header has 4.'
- [ ] preview people.csv prints 'name: text, age: number, member: boolean, code: text'.
