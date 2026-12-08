class Token {
  #secret;
  constructor(s) { this.#secret = s; }
  static isToken(obj) { return #secret in obj; }
  matches(other) { return Token.isToken(other) && other.#secret === this.#secret; }
}
const a = new Token("x1"), b = new Token("x1");
const fake = { secret: "x1" };
console.log(Token.isToken(a), Token.isToken(fake));
console.log(a.matches(b), a.matches(fake));
