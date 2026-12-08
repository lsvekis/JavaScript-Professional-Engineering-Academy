const swimmer = (self) => ({ swim: () => self.name + " swims" });
const flyer = (self) => ({ fly: () => self.name + " flies" });
const quacker = (self) => ({ speak: () => self.name + " quacks" });
function create(name, ...abilities) {
  const self = { name };
  for (const ability of abilities) Object.assign(self, ability(self));
  return self;
}
const duck = create("Daisy", swimmer, flyer, quacker);
const rubber = create("Squeaky", swimmer, quacker);
const penguin = create("Pip", swimmer);
for (const c of [duck, rubber, penguin]) console.log(c.name + ": " + Object.keys(c).filter((k) => k !== "name").join(", "));
console.log(typeof penguin.fly);
