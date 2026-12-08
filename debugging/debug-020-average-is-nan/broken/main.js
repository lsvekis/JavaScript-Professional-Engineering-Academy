const workouts = [];
let sum = 0;
for (const minutes of workouts) {
  sum += minutes;
}
const average = sum / workouts.length;
console.log(`Average: ${average} minutes`);
