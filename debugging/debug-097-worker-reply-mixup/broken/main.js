const worker = new Worker(URL.createObjectURL(new Blob([`
  onmessage = ({ data }) => {
    const reply = () => postMessage({ id: data.id, value: data.task === "sum" ? 5050 : data.input * 2 });
    data.task === "sum" ? setTimeout(reply, 50) : reply();
  };
`], { type: "text/javascript" })));
let nextId = 1;
function run(task, input) {
  return new Promise((resolve) => {
    worker.onmessage = (e) => resolve(e.data.value);
    worker.postMessage({ id: nextId++, task, input });
  });
}
const [sum, double] = await Promise.race([
  Promise.all([run("sum"), run("double", 21)]),
  new Promise((r) => setTimeout(() => r(["(no answer)", 42]), 400))
]);
console.log("sum: " + sum + ", double: " + double);
worker.terminate();
