// stats(fs, file) reads the file (utf8) and resolves to { lines, words, chars }
//   lines: number of lines (a trailing newline does not start a new line)
//   words: whitespace-separated words
//   chars: length of the text
// Then print: "<file>: <lines> lines, <words> words, <chars> chars"
const fs = academy.fs({ "poem.txt": "Roses are red\nViolets are blue\n" });
