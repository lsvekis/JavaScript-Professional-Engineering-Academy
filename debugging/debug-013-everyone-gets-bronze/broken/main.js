const points = 1250;
let tier = "None";
if (points >= 100) {
  tier = "Bronze";
} else if (points >= 500) {
  tier = "Silver";
} else if (points >= 1000) {
  tier = "Gold";
}
console.log("Tier:", tier);
