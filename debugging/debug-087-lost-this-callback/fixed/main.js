class Stopwatch {
  constructor() { this.ticks = 0; }
  tick() { this.ticks++; }
  run(times) {
    for (let i = 0; i < times; i++) setTimeout(() => this.tick(), 10 * i);
    setTimeout(() => console.log("ticks: " + this.ticks), 10 * times);
  }
}
new Stopwatch().run(3);
