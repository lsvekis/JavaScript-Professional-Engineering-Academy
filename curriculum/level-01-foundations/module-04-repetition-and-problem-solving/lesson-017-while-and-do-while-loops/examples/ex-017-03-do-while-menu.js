let attempts = 0;
do {
  attempts++;
  console.log("Showing menu, attempt", attempts);
} while (attempts < 0);
console.log("attempts:", attempts);
