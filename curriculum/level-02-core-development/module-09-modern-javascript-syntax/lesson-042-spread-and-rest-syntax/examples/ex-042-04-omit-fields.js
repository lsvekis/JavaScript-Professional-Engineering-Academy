const user = { id: 3, name: "Linus", password: "hunter2", email: "linus@example.com" };
const { password, ...publicUser } = user;
console.log(publicUser);
