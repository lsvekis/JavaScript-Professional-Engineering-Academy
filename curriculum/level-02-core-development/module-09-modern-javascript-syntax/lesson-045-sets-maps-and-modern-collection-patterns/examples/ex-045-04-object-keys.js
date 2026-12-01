const ada = { name: "Ada" };
const grace = { name: "Grace" };
const lastSeen = new Map([[ada, "Mon"], [grace, "Tue"]]);
console.log(lastSeen.get(ada));
console.log(lastSeen.get({ name: "Ada" }));
