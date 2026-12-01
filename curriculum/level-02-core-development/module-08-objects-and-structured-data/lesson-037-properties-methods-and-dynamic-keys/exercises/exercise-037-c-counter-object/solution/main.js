const counter = {
  count: 0,
  step: 1,
  increment() {
    this.count += this.step;
    return this.count;
  },
  reset() {
    this.count = 0;
  },
  setStep(n) {
    this.step = n;
    return this;
  }
};
counter.increment();
counter.setStep(5).increment();
console.log(counter.count);
counter.reset();
console.log(counter.count);
