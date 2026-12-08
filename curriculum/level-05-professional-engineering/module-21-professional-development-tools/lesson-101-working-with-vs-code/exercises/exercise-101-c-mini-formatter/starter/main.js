// format(text) applies these rules, in order:
//  1. tabs at the start of a line become 2 spaces each
//  2. trailing spaces are removed from every line
//  3. more than one blank line in a row becomes one blank line
//  4. the file ends with exactly one newline
const messy = "function hi() {\n\treturn 1;   \n}\n\n\n\nhi();  \n\n";
console.log(JSON.stringify(format(messy)));
