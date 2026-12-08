const screen = [];
let classes = [];
let loading = true;
const render = () => screen.push(loading ? "Loading…" : classes.length ? classes.join(", ") : "No classes this week");
render();
Promise.resolve(["Yoga", "Spin"]).then((data) => { classes = data; loading = false; render(); console.log(screen); });
