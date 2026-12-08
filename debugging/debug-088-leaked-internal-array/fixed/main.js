class Team {
  #members = [];
  join(name) {
    if (this.#members.length >= 3) throw new Error("Team is full");
    this.#members.push(name);
  }
  get members() { return [...this.#members]; }
}
const team = new Team();
["Ada", "Ben", "Cy"].forEach((n) => team.join(n));
team.members.push("Dee", "Eve");
let blocked = "";
try { team.join("Fay"); } catch (e) { blocked = e.message; }
console.log(team.members.length + " members, add blocked: " + blocked);
