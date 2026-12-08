const rules = [{ min: 0, cols: 1 }, { min: 600, cols: 2 }, { min: 900, cols: 3 }, { min: 1200, cols: 4 }];
const columns = (width) => rules.filter((r) => width >= r.min).at(-1).cols;
console.log(columns(400), columns(800), columns(1100), columns(1600));
