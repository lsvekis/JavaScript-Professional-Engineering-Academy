function greeting(now = () => new Date()) {
  const hour = now().getUTCHours();
  return hour < 12 ? "Good morning" : hour < 18 ? "Good afternoon" : "Good evening";
}
const at = (h) => () => new Date(Date.UTC(2026, 11, 7, h));
console.log(greeting(at(8)), "|", greeting(at(12)), "|", greeting(at(17)), "|", greeting(at(22)));
