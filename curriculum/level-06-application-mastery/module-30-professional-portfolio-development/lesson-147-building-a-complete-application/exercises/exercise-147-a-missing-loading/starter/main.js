const screen = [];
let classes = [];
const render = () => screen.push(classes.length ? classes.join(", ") : "No classes this week");
render();                                                   // before data arrives
Promise.resolve(["Yoga", "Spin"]).then((data) => { classes = data; render(); console.log(screen); });
