const bucket = (id) => { let h = 0; for (const ch of id) h = (h * 31 + ch.charCodeAt(0)) >>> 0; return h % 100; };
const isOn = (userId, percent) => bucket(userId) < percent;
const answers = new Set(Array.from({ length: 50 }, () => isOn("user-7", 30)));
console.log("user-7: " + (answers.size === 1 ? "same answer every time" : "answers differ"));
