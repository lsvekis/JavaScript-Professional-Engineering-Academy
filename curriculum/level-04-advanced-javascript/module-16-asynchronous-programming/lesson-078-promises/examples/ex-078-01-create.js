function rollDice(seed) {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      if (seed < 1) reject(new Error("Seed must be positive"));
      else resolve((seed * 7) % 6 + 1);
    }, 10);
  });
}
rollDice(3).then((n) => console.log("rolled", n));
rollDice(0).catch((err) => console.log("failed:", err.message));
