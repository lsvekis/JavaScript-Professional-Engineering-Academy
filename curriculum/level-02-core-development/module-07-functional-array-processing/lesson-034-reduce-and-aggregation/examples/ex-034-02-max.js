const scores = [72, 95, 88];
const best = scores.reduce((max, s) => (s > max ? s : max), scores[0]);
console.log(best);
console.log(Math.max(...scores));
