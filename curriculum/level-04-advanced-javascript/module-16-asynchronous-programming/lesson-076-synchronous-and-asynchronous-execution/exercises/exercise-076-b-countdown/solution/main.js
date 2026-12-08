function countdown() {
  for (let i = 3; i >= 1; i--) {
    setTimeout(() => console.log(String(i)), (3 - i) * 30);
  }
  setTimeout(() => console.log("Lift off!"), 90);
}
countdown();
