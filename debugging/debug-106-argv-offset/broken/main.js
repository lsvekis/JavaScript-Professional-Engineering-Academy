const process = academy.process({ script: "greet.js", args: ["Ada"] });
const name = process.argv[1] || "world";
console.log("Hello, " + name + "!");
