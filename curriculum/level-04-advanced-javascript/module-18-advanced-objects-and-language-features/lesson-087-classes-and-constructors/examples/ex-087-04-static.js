class Temperature {
  constructor(celsius) { this.celsius = celsius; }
  static fromFahrenheit(f) { return new Temperature(Math.round((f - 32) * 5 / 9)); }
  static compare(a, b) { return a.celsius - b.celsius; }
  toString() { return this.celsius + "°C"; }
}
const temps = [new Temperature(19), Temperature.fromFahrenheit(27), new Temperature(4)];
temps.sort(Temperature.compare);
console.log(temps.map(String).join(", "));
console.log(typeof temps[0].fromFahrenheit);
