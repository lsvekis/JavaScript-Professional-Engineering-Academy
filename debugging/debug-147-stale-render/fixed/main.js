const state = { title: "Yoga", left: 3 };
const screen = [];
const render = () => screen.push(state.title + ": " + state.left + " left");
function book() { state.left -= 1; render(); }
render();
book();
console.log(screen.join("\n"));
