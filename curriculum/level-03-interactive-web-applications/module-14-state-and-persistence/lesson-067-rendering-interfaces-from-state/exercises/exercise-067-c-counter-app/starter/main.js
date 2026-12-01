// state = { value: 0 }. One delegated listener on #app calls
// update(action) then render(). render sets #value to the value and
// #note to "Negative!" when value < 0, otherwise "".
// Click: inc, inc, dec, dec, dec, then log value and note.
