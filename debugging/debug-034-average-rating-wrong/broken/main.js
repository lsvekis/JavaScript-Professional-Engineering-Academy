const reviews = [{ stars: 4 }, { stars: 5 }, { stars: 3 }];
const sum = reviews.reduce((acc, r) => acc + r.stars, reviews.length);
const average = sum / reviews.length;
console.log(`Average: ${average.toFixed(2)}`);
