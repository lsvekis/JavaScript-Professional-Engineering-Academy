const checkPostcode = (v) => (/^[A-Z]\d[A-Z] ?\d[A-Z]\d$/i.test(v.trim()) ? "" : "Invalid postcode");
const cases = [["M5V 2T6", ""], ["m5v2t6", ""], ["12345", "Invalid postcode"]];
for (const [input, expected] of cases) {
  console.log(input, checkPostcode(input) === expected ? "pass" : "FAIL");
}
