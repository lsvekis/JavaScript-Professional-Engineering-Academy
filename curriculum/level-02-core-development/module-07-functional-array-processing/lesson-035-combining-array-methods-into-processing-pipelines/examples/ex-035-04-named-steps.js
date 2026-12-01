const isActive = (u) => u.active;
const byNewest = (a, b) => b.joined - a.joined;
const toName = (u) => u.name;
const users = [
  { name: "Ada", active: true, joined: 2021 },
  { name: "Bo", active: false, joined: 2024 },
  { name: "Cy", active: true, joined: 2023 }
];
console.log(users.filter(isActive).sort(byNewest).map(toName));
