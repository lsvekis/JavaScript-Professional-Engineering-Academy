function summarize(scores) {
  if (scores.length === 0) return "No scores";
  let sum = 0;
  for (const s of scores) sum += s;
  const best = Math.max(...scores);
  const average = (sum / scores.length).toFixed(1);
  return `${scores.length} scores, best ${best}, average ${average}`;
}
console.log(summarize([70, 85, 92]));
console.log(summarize([]));
