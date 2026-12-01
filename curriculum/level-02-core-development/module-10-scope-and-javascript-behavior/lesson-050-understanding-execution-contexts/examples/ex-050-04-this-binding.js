const timer = {
  label: "Tea",
  regular() { return this.label; },
  nested() {
    const arrow = () => this.label;
    return arrow();
  }
};
const loose = timer.regular;
console.log(timer.regular());
console.log(timer.nested());
try {
  loose();
} catch (e) {
  console.log(e.name);
}
