// In Node.js: import { readFile } from "node:fs/promises";
const fs = academy.fs({ "notes.txt": "Buy milk\nCall Sam" });
console.log("1. start reading");
fs.readFile("notes.txt", "utf8").then((text) => console.log("3. file has", text.split("\n").length, "lines"));
console.log("2. keep working while the disk is busy");
