// Ability functions take self and return methods:
//   canAttack(self) -> { attack(target) } returns "<name> hits <target> for <power>"
//   canHeal(self)   -> { heal() } adds 10 to self.hp and returns the new hp
// createCharacter(name, stats, ...abilities) returns { name, ...stats } with the abilities mixed in.
const knight = createCharacter("Knight", { hp: 30, power: 7 }, canAttack);
const cleric = createCharacter("Cleric", { hp: 20, power: 3 }, canAttack, canHeal);
console.log(knight.attack("orc"));
console.log(cleric.heal(), cleric.attack("bat"));
console.log(typeof knight.heal);
