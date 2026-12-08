const source = `
  const tasks = {
    square: (n) => n * n,
    reverse: (s) => s.split("").reverse().join(""),
    fail: () => { throw new Error("Task failed on purpose"); }
  };
  onmessage = ({ data: { id, task, input } }) => {
    try { postMessage({ id, ok: true, value: tasks[task](input) }); }
    catch (err) { postMessage({ id, ok: false, error: err.message }); }
  };
`;
function createWorkerClient(src) {
  const worker = new Worker(URL.createObjectURL(new Blob([src], { type: "text/javascript" })));
  const waiting = new Map();
  let nextId = 1;
  worker.onmessage = ({ data }) => {
    const { resolve, reject } = waiting.get(data.id);
    waiting.delete(data.id);
    data.ok ? resolve(data.value) : reject(new Error(data.error));
  };
  return {
    run: (task, input) => new Promise((resolve, reject) => {
      const id = nextId++;
      waiting.set(id, { resolve, reject });
      worker.postMessage({ id, task, input });
    }),
    close: () => worker.terminate()
  };
}
const client = createWorkerClient(source);
console.log(await Promise.all([client.run("square", 12), client.run("reverse", "worker")]));
try { await client.run("fail"); } catch (e) { console.log("caught: " + e.message); }
client.close();
