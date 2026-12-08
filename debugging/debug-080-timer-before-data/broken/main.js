let users = [];
fetch("https://api.example.com/users")
  .then((res) => res.json())
  .then((list) => { users = list; });
setTimeout(() => console.log("Report: " + users.length + " users"), 0);
