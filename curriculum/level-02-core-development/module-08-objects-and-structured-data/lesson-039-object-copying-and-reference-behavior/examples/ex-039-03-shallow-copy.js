const user = { name: "Ada", prefs: { theme: "light" } };
const copy = { ...user };
copy.name = "Grace";
copy.prefs.theme = "dark";
console.log(user.name, user.prefs.theme);
