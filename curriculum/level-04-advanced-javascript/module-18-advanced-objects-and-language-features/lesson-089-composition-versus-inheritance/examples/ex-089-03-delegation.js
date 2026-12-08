class ConsoleLogger { log(msg) { console.log("[log] " + msg); } }
class MemoryLogger { constructor() { this.lines = []; } log(msg) { this.lines.push(msg); } }
class Checkout {
  #logger;
  constructor(logger) { this.#logger = logger; }
  pay(total) {
    this.#logger.log("paid " + total.toFixed(2));
    return { paid: total };
  }
}
new Checkout(new ConsoleLogger()).pay(12);
const memory = new MemoryLogger();
new Checkout(memory).pay(5.5);
console.log(memory.lines);
