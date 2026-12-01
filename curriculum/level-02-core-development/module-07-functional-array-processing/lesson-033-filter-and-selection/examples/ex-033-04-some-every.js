const ages = [19, 24, 17, 31];
console.log(ages.some((a) => a < 18));
console.log(ages.every((a) => a >= 18));
console.log([].every((a) => a > 100), [].some((a) => a > 100));
