const canvas = document.querySelector("#c");
const ctx = canvas.getContext("2d");
const ball = { x: 20, y: 60, speed: 120 };
let last = null, frames = 0;
await new Promise((done) => {
  function frame(time) {
    if (last !== null) ball.x += ball.speed * (time - last) / 1000;
    last = time;
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    ctx.beginPath();
    ctx.arc(ball.x, ball.y, 10, 0, Math.PI * 2);
    ctx.fillStyle = "#f97316";
    ctx.fill();
    frames++;
    if (frames < 10) requestAnimationFrame(frame); else done();
  }
  requestAnimationFrame(frame);
});
console.log("frames drawn:", frames);
console.log("ball moved right:", ball.x > 20);
