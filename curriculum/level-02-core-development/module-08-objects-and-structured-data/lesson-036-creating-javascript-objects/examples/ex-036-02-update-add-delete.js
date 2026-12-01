const user = { name: "Grace", role: "viewer" };
user.role = "editor";
user.email = "grace@example.com";
delete user.email;
console.log(user);
console.log(user.email);
