const playerProto = {
  pick(item) { this.items.push(item); return this; }
};
function makePlayer(name) {
  const p = Object.create(playerProto);
  p.name = name;
  p.items = [];
  return p;
}
const ana = makePlayer("Ana").pick("sword");
const bo = makePlayer("Bo").pick("map");
console.log(ana.name + ": " + ana.items.join(", "));
console.log(bo.name + ": " + bo.items.join(", "));
