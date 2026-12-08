let users = [];
await fetch("https://api.example.com/users")
  .then((res) => res.json())
  .then((list) => { users = list; });
console.log("Report: " + users.length + " users");
