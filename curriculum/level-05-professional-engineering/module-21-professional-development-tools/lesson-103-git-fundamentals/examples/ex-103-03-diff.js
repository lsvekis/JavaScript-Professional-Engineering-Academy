function diff(a, b) {
  const A = a.split("\n"), B = b.split("\n");
  const L = Array.from({ length: A.length + 1 }, () => Array(B.length + 1).fill(0));
  for (let i = A.length - 1; i >= 0; i--) for (let j = B.length - 1; j >= 0; j--) L[i][j] = A[i] === B[j] ? L[i + 1][j + 1] + 1 : Math.max(L[i + 1][j], L[i][j + 1]);
  const out = []; let i = 0, j = 0;
  while (i < A.length && j < B.length) {
    if (A[i] === B[j]) { out.push("  " + A[i]); i++; j++; }
    else if (L[i + 1][j] >= L[i][j + 1]) out.push("- " + A[i++]);
    else out.push("+ " + B[j++]);
  }
  while (i < A.length) out.push("- " + A[i++]);
  while (j < B.length) out.push("+ " + B[j++]);
  return out;
}
const before = "function total(items) {\n  let sum = 0;\n  return sum;\n}";
const after = "function total(items) {\n  let sum = 0;\n  for (const i of items) sum += i.price;\n  return sum;\n}";
diff(before, after).forEach((line) => console.log(line));
