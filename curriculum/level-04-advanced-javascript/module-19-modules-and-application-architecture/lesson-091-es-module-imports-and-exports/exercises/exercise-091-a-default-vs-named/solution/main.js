const mod = (code) => "data:text/javascript," + encodeURIComponent(code + "\n// " + Math.random());
const dates = await import(mod(`
  export default function formatDate(d) { return d.toISOString().slice(0, 10); }
  export const WEEKDAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
`));
const { default: formatDate, WEEKDAYS } = dates;
try {
  const d = new Date(Date.UTC(2026, 11, 2));
  console.log(formatDate(d), WEEKDAYS[d.getUTCDay()]);
} catch (e) {
  console.log(e.name);
}
