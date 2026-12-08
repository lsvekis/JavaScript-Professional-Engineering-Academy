const workouts = [];
let sum = 0;
for (const minutes of workouts) {
  sum += minutes;
}
const average = workouts.length > 0 ? sum / workouts.length : 0;
console.log(`Average: ${average} minutes`);
