const canvas = document.querySelector("#c");
const ctx = canvas.getContext("2d");
// drawGrid(ctx, size) draws vertical and horizontal lines every `size` pixels (starting at size, not 0)
// in colour "#000000" with lineWidth 1, and returns { vertical, horizontal } line counts.
console.log(drawGrid(ctx, 40));
