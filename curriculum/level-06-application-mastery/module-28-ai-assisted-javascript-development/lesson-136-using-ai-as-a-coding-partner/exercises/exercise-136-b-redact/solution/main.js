function redact(text) {
  return text
    .replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, "[email]")
    .replace(/\b(sk|key)_[A-Za-z0-9]{8,}/g, "[key]")
    .replace(/\b\d{13,16}\b/g, "[card]");
}
const log = "User ada@example.com paid with 4111111111111111 using key_ab12cd34ef56; retry for sam@example.org failed";
console.log(redact(log));
