const profile = { name: "Ada", langs: ["js", "py"] };
localStorage.setItem("profile", JSON.stringify(profile));
console.log(localStorage.getItem("profile"));
