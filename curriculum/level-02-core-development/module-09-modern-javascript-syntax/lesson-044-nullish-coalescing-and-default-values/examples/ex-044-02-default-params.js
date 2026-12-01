function makeBadge(name, color = "blue") {
  return `${name} [${color}]`;
}
console.log(makeBadge("Ada"));
console.log(makeBadge("Grace", undefined));
console.log(makeBadge("Alan", null));
