let profile = null;
setTimeout(() => {
  profile = { name: "Ada" };
  console.log("inside the timer:", profile.name);
}, 50);
console.log("right after scheduling:", profile);
