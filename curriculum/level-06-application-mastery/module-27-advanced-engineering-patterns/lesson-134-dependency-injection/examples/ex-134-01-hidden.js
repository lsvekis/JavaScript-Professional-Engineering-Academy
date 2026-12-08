function isLateHidden(deadline) {
  return new Date() > new Date(deadline);          // hidden dependency: the real clock
}
function isLate(deadline, now = () => new Date()) {
  return now() > new Date(deadline);               // injected, with a sensible default
}
const fixed = () => new Date("2026-03-10T12:00:00Z");
console.log("injected, before:", isLate("2026-03-11T00:00:00Z", fixed));
console.log("injected, after:", isLate("2026-03-09T00:00:00Z", fixed));
console.log("hidden result depends on today:", typeof isLateHidden("2026-03-11T00:00:00Z"));
