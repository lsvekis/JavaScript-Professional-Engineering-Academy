const lines = ["Given a full class", "When I join", "Then I am number 1", "And I get an email"];
for (const line of lines) {
  const [word, ...rest] = line.split(" ");
  const kind = word === "And" ? "Given" : word;
  console.log(kind + ": " + rest.join(" "));
}
