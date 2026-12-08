# Modular Component Library: requirements

## Problem

Component libraries separate what a component knows (which tab is selected, which panels are open) from how it looks. Models written as classes with private fields cannot be put into an invalid state from outside, and an event emitter lets the page react to changes. The DOM adapters then add the ARIA roles and keyboard behaviour that make each component accessible.

## User stories

- As a developer, I want to add a component by writing data-component in HTML.
- As a keyboard user, I want tabs that follow the arrow keys.
- As a maintainer, I want component state that cannot be corrupted from outside.

## Functional requirements

1. Emitter: on(type, handler) returns an unsubscribe function; emit(type, detail) calls every handler and returns how many ran.
2. TabsModel(count, start): private index; select wraps around; next, prev, first, last; emits 'change' { index, previous } only when the index changes; fewer than 1 tab throws RangeError.
3. DisclosureGroup(count, { multiple }): toggle(i) opens or closes a panel; single mode closes the others; emits 'toggle' { index, open }.
4. Switch: role='switch' with aria-checked.
5. Tabs: role=tablist/tab/tabpanel, aria-selected, roving tabindex, ArrowLeft/ArrowRight/Home/End.
6. Accordion: buttons with aria-expanded and aria-controls; panels hidden when closed.
7. Every component writes to a shared event log.

## Acceptance criteria

- [ ] Pressing ArrowLeft on the first tab selects the last tab.
- [ ] Opening a second accordion item closes the first.
- [ ] Object.keys(new TabsModel(3)) is [] because the state is private.
