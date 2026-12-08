// Run as: node greet.js Ada --shout
const process = academy.process({ script: "greet.js", args: ["Ada", "--shout"] });
const [, script, ...args] = process.argv;
console.log("script:", script);
const name = args.find((a) => !a.startsWith("--")) || "world";
let greeting = "Hello, " + name + "!";
if (args.includes("--shout")) greeting = greeting.toUpperCase();
console.log(greeting);
