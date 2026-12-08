const canvas = document.querySelector("#c");
const ctx = canvas.getContext("2d");
ctx.fillStyle = "#ff0000"; ctx.fillRect(0, 0, 100, 120);
ctx.fillStyle = "#0000ff"; ctx.fillRect(100, 0, 100, 120);
// 1. Write a worker that receives ImageData.data (a Uint8ClampedArray's buffer, transferred),
//    converts every pixel to gray = Math.round(0.3 * r + 0.59 * g + 0.11 * b), and transfers it back.
// 2. grayscale(ctx) reads the pixels, sends them, waits, and puts the result back on the canvas.
// 3. Print the colour of pixel (50, 60) and (150, 60) after grayscale as "r,g,b".
