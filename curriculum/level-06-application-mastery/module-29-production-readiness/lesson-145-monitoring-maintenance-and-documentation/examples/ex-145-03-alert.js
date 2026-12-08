const minutes = [
  { requests: 500, errors: 3 }, { requests: 520, errors: 40 }, { requests: 480, errors: 2 },
  { requests: 510, errors: 31 }, { requests: 495, errors: 35 }, { requests: 505, errors: 28 }
];
const threshold = 0.05, needed = 3;
let streak = 0;
minutes.forEach((m, i) => {
  const rate = m.errors / m.requests;
  streak = rate > threshold ? streak + 1 : 0;
  const state = streak >= needed ? "ALERT" : rate > threshold ? "watch" : "ok";
  console.log("minute " + (i + 1) + ": " + (rate * 100).toFixed(1) + "% " + state);
});
