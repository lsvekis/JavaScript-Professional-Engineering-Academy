const usd = [10, 45.5, 3];
const RATE = 0.9;
const euros = usd.map((x) => "€" + (x * RATE).toFixed(2));
console.log(euros.join(", "));
