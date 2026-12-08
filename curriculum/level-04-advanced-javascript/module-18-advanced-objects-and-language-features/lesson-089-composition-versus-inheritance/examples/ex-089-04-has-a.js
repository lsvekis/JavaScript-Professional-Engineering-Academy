class PetrolEngine { start() { return "vroom"; } get range() { return 600; } }
class ElectricEngine { start() { return "hum"; } get range() { return 400; } }
class Car {
  constructor(model, engine) { this.model = model; this.engine = engine; }
  start() { return this.model + " goes " + this.engine.start(); }
  swapEngine(engine) { this.engine = engine; return this; }
}
const car = new Car("Roadster", new PetrolEngine());
console.log(car.start(), car.engine.range);
car.swapEngine(new ElectricEngine());
console.log(car.start(), car.engine.range);
