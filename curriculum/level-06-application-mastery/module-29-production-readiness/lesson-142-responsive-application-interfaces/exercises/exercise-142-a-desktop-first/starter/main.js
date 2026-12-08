// max-width rules written desktop-first, checked in the wrong order
const rules = [{ max: 1200, cols: 3 }, { max: 900, cols: 2 }, { max: 600, cols: 1 }];
const columns = (width) => (rules.find((r) => width <= r.max) ?? { cols: 4 }).cols;
console.log(columns(400), columns(800), columns(1100), columns(1600));
