let marks = [];
const mark = (label) => marks.push(label);
mark("start");
const data = Array.from({ length: 20000 }, (_, i) => (i * 7919) % 20000);
mark("data ready");
data.sort((a, b) => a - b);
mark("end");
console.log("sorted " + data.length + " items");
console.log("measured only the sort: " + (marks.indexOf("start") > marks.indexOf("data ready") - 1 && marks[0] !== "start"));
