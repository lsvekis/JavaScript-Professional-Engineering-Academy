class Score {
  #points = 0;
  add(n) { if (n > 0 && n <= 10) this.#points += n; }
  get points() { return this.#points; }
}
const s = new Score();
s.add(5);
s._points = 9999;
console.log(s.points);
