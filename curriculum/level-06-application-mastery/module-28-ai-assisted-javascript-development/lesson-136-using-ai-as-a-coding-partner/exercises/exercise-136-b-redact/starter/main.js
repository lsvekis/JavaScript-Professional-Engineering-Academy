// redact(text) replaces:
//   email addresses with [email]
//   anything that looks like an API key: "sk_" or "key_" followed by 8 or more letters/digits, with [key]
//   runs of 13 to 16 digits (card numbers) with [card]
const log = "User ada@example.com paid with 4111111111111111 using key_ab12cd34ef56; retry for sam@example.org failed";
console.log(redact(log));
