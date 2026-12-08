const lines = ["Given a full class", "When I join", "Then I am number 1", "And I get an email"];
let previous = "Given";
for (const line of lines) {
  const [word, ...rest] = line.split(" ");
  const kind = word === "And" ? previous : word;
  previous = kind;
  console.log(kind + ": " + rest.join(" "));
}
