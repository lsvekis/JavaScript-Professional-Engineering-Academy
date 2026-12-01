const inputs = ["add", "add", "quit", "add"];
let i = 0;
let added = 0;
while (inputs[i] !== "quit") {
  added++;
  i++;
}
console.log("Commands before quit:", added);
