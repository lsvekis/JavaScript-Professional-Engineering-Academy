const log = [];
function c() { log.push("c"); }
function b() { log.push("b start"); c(); log.push("b end"); }
function a() { log.push("a start"); b(); log.push("a end"); }
a();
console.log(log.join(" > "));
