# Password Strength Explorer: requirements

## Problem

People choose weak passwords because nobody tells them why a password is weak. This explorer checks length, character variety and a list of very common passwords, then gives a label and concrete advice. It runs only in the page: nothing is stored or sent.

## User stories

- As a user, I want to see why my password is weak.
- As a user, I want advice I can act on straight away.
- As a developer, I want the scoring rules tested.

## Functional requirements

1. Check for lower-case letters, capitals, digits and symbols by looping over the characters.
2. Score 1 point for 8+ characters, 1 more for 12+, and 1 for each kind of character (0–6).
3. Label scores 0–2 Weak, 3–4 Fair, 5 Strong and 6 Very strong.
4. Treat a password from the common list as Weak with a score of 0, whatever it contains.
5. Give advice for everything that is missing.
6. Update while typing; never store or send the password.

## Acceptance criteria

- [ ] 'sunflower' scores 2 and is Weak, with advice to add capitals, digits and symbols.
- [ ] 'Sunflower-42-Garden' scores 6: Very strong.
- [ ] 'Password1' is not on the list but 'password' is: it scores 0.
