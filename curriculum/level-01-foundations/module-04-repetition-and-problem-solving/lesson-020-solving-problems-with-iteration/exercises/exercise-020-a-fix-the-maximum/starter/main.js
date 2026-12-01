const lossesPerDay = [-30, -5, -12];
let smallestLoss = 0;
for (const v of lossesPerDay) {
  if (v > smallestLoss) smallestLoss = v;
}
console.log("Smallest loss:", smallestLoss);
