const canAttack = (self) => ({ attack(target) { return self.name + " hits " + target + " for " + self.power; } });
const canHeal = (self) => ({ heal() { self.hp += 10; return self.hp; } });
function createCharacter(name, stats, ...abilities) {
  const self = { name, ...stats };
  for (const ability of abilities) Object.assign(self, ability(self));
  return self;
}
const knight = createCharacter("Knight", { hp: 30, power: 7 }, canAttack);
const cleric = createCharacter("Cleric", { hp: 20, power: 3 }, canAttack, canHeal);
console.log(knight.attack("orc"));
console.log(cleric.heal(), cleric.attack("bat"));
console.log(typeof knight.heal);
