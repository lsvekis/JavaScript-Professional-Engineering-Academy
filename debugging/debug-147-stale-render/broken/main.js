const state = { title: "Yoga", left: 3 };
const screen = [];
const render = () => screen.push(state.title + ": " + state.left + " left");
function book() { render(); state.left -= 1; }
render();
book();
console.log(screen.join("\n"));
