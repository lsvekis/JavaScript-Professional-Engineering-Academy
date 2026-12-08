const started = Date.now();
setTimeout(() => console.log("timer ran after the loop:", Date.now() - started >= 30), 0);
let total = 0;
while (Date.now() - started < 30) total++; // about 30 ms of busy work
console.log("loop finished:", total > 0);
