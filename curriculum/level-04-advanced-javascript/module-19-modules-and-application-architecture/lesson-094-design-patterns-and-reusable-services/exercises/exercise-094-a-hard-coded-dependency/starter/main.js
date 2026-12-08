function createGreeter() {
  return {
    greet(name) {
      const hour = new Date().getHours();
      return (hour < 12 ? "Good morning, " : "Good afternoon, ") + name;
    }
  };
}
// This test must pass at any time of day:
const greeter = createGreeter({ now: () => new Date(2026, 0, 1, 9, 0) });
console.log(greeter.greet("Ada"));
