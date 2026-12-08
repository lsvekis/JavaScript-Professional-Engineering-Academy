const res = await fetch("https://api.example.com/users");
const users = await res.json();
console.log(Array.isArray(users), users.length);
for (const u of users) console.log(`${u.name} <${u.email}> (${u.role})`);
