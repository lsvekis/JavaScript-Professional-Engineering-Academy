const votes = ["tea", "coffee", "tea", "juice", "tea", "coffee"];
const tally = {};
votes.forEach((vote) => {
  tally[vote] = (tally[vote] || 0) + 1;
});
console.log(Object.entries(tally).map(([k, v]) => `${k}: ${v}`).join(", "));
