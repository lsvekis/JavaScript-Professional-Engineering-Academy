class Score {
  constructor() { this._points = 0; }
  add(n) { if (n > 0 && n <= 10) this._points += n; }
  get points() { return this._points; }
}
const s = new Score();
s.add(5);
s._points = 9999;
console.log(s.points);
