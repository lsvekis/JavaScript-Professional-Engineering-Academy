function createGreeter({ now = () => new Date() } = {}) {
  return {
    greet(name) {
      const hour = now().getHours();
      return (hour < 12 ? "Good morning, " : "Good afternoon, ") + name;
    }
  };
}
const greeter = createGreeter({ now: () => new Date(2026, 0, 1, 9, 0) });
console.log(greeter.greet("Ada"));
