class Duck {
  constructor(name) { this.name = name; }
  swim() { return this.name + " swims"; }
  fly() { return this.name + " flies"; }
}
class RubberDuck extends Duck {
  fly() { throw new Error(this.name + " cannot fly"); }
}
const toys = [new Duck("Daisy"), new RubberDuck("Squeaky")];
for (const d of toys) {
  try { console.log(d.swim() + ", " + d.fly()); }
  catch (e) { console.log("Error: " + e.message); }
}
