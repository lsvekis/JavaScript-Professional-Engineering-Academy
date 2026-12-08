const canvas = document.querySelector("#c");
const ctx = canvas.getContext("2d");
const values = [3, 8, 5, 10, 6];
// toPoints(values, width, height, padding) returns [{x, y}] where:
//   x spreads evenly from padding to width - padding
//   y maps 0 to height - padding and the max value to padding (higher values are higher on screen)
// Draw a line through the points and a small circle at each. Print the points.
