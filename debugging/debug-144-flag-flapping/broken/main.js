const isOn = (userId, percent) => Math.random() * 100 < percent;
const answers = new Set(Array.from({ length: 50 }, () => isOn("user-7", 30)));
console.log("user-7: " + (answers.size === 1 ? "same answer every time" : "answers differ"));
