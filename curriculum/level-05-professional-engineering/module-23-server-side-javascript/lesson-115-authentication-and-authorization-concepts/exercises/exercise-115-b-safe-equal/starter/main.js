// safeEqual(a, b) returns true only if the strings are identical.
// It must look at every character of the longer string (no early return inside the loop),
// combining differences with |= so the time taken does not reveal where they differ.
console.log(safeEqual("abc123", "abc123"), safeEqual("abc123", "abc124"), safeEqual("abc", "abcd"));
