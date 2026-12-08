console.log("requesting user 1");
const response = await fetch("https://api.example.com/users/1");
const user = await response.json();
console.log("received:", user.name, "(" + user.role + ")");
