let n = 4096;
let digitSum = 0;
while (n > 0) {
  digitSum += n % 10;
  n = Math.floor(n / 10);
}
console.log("Digit sum:", digitSum);
