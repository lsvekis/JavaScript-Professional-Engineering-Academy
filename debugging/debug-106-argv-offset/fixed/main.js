const process = academy.process({ script: "greet.js", args: ["Ada"] });
const name = process.argv[2] || "world";
console.log("Hello, " + name + "!");
