const FREE_MINUTES = 30;
const HOURLY_RATE = 3;
const DAILY_MAX = 15;
const minutes = 200;
let fee;
if (minutes <= FREE_MINUTES) {
  fee = 0;
} else {
  fee = Math.ceil(minutes / 60) * HOURLY_RATE;
  if (fee > DAILY_MAX) fee = DAILY_MAX;
}
console.log(`${minutes} minutes: $${fee}`);
