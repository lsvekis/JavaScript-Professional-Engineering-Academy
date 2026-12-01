const names = ["Ana", "Ben", "Bea", "Cal"];
let match = "";
for (const name of names) {
  if (name.startsWith("B")) {
    match = name;
    break;
  }
}
console.log("First B name:", match);
