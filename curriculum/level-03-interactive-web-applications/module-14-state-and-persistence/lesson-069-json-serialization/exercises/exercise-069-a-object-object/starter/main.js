const profile = { name: "Ada", langs: ["js", "py"] };
localStorage.setItem("profile", profile);
console.log(localStorage.getItem("profile"));
