const account = { name: "Grace", plan: "free", seats: 1 };
const upgraded = { ...account, plan: "team", seats: 5 };
console.log(account);
console.log(upgraded);
