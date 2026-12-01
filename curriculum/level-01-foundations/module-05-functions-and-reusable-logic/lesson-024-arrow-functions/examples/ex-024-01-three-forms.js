function areaA(w, h) {
  return w * h;
}
const areaB = function (w, h) {
  return w * h;
};
const areaC = (w, h) => w * h;
console.log(areaA(2, 3), areaB(2, 3), areaC(2, 3));
