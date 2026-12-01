const correctPin = "2580";
const typed = ["1111", "0000", "2580", "9999"];
const MAX_ATTEMPTS = 3;
let attempts = 0;
let unlocked = false;
while (!unlocked && attempts < MAX_ATTEMPTS) {
  unlocked = typed[attempts] === correctPin;
  attempts++;
}
console.log(unlocked ? `Unlocked after ${attempts} attempts` : "Locked");
