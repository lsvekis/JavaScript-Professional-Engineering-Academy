const total = 40, days = 10;
const remaining = [40, 38, 35, 35, 31, 28, 27];           // story points left at the end of each day so far
remaining.forEach((r, d) => {
  const ideal = total - (total / days) * d;
  console.log("day " + d, String(r).padStart(2), "left | ideal", ideal.toFixed(0).padStart(2), r > ideal ? "behind" : "on track");
});
const perDay = (total - remaining.at(-1)) / (remaining.length - 1);
console.log("pace", perDay.toFixed(2), "points/day; projected finish day", Math.ceil(total / perDay));
