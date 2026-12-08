const canvas = document.querySelector("#c");
const ctx = canvas.getContext("2d");
let x = 10;
await new Promise((done) => {
  function frame() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    ctx.fillStyle = "#7c3aed";
    ctx.fillRect(x, 50, 20, 20);
    x += 15;
    if (x < 160) requestAnimationFrame(frame); else done();
  }
  requestAnimationFrame(frame);
});
console.log("start pixel cleared: " + (ctx.getImageData(15, 55, 1, 1).data[3] === 0));
