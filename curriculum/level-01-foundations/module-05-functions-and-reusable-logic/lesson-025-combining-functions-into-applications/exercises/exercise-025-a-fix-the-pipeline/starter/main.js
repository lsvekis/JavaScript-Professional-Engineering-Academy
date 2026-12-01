const parse = (text) => Number(text);
const double = (n) => n * 2;
const format = (n) => `$${n.toFixed(2)}`;
console.log(double(format(parse("7.5"))));
