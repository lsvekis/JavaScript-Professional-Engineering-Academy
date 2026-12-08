const letters = ["a", "b"];
const it = letters[Symbol.iterator]();
console.log(it.next());
console.log(it.next());
console.log(it.next());
const range = {
  from: 1, to: 3,
  [Symbol.iterator]() {
    let current = this.from;
    const last = this.to;
    return { next: () => current <= last ? { value: current++, done: false } : { value: undefined, done: true } };
  }
};
console.log([...range], Math.max(...range));
