const points = 1250;
let tier = "None";
if (points >= 1000) {
  tier = "Gold";
} else if (points >= 500) {
  tier = "Silver";
} else if (points >= 100) {
  tier = "Bronze";
}
console.log("Tier:", tier);
