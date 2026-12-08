const board = [{ name: "Ada", score: 75 }, { name: "Sam", score: 92 }, { name: "Zoe", score: 81 }];
const topScore = (list) => list.sort((a, b) => b.score - a.score)[0].score;   // "simplified"
console.log("top: " + topScore(board));
console.log("board: " + board.map((p) => p.name + " " + p.score).join(", "));
