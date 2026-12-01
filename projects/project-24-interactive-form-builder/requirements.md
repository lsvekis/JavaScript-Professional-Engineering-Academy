# Interactive Form Builder: requirements

## Problem

Event organisers keep asking for slightly different sign-up forms. A form builder lets them describe fields as data (type, label, required) and see the real form straight away. The preview must be accessible and must validate required fields, and the definition must be exportable as JSON.

## User stories

- As an organiser, I want to add 'Dietary needs' and see it in the form.
- As an organiser, I want to put Email first.
- As an organiser, I want to save the design and load it later.

## Functional requirements

1. Add a field with a type (text, email, number, checkbox), a label and a required flag; reject empty or duplicate labels.
2. Move a field up or down and remove it.
3. Render the field list with Up, Down and Remove buttons (disabled at the ends).
4. Build the preview with createElement: every input has a <label for> and required fields are marked.
5. On preview submit, report missing required fields.
6. Export the definition as formatted JSON and import it back, rejecting invalid JSON.

## Acceptance criteria

- [ ] The builder starts with Name and Email; the preview has two labelled inputs.
- [ ] Adding 'Age' (number) adds a third field.
- [ ] Moving Email up makes it first in the preview.
- [ ] Submitting the empty preview reports 'Missing: Name, Email'.
