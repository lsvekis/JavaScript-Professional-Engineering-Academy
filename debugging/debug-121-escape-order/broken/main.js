function escapeHtml(s) {
  return s.replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/&/g, "&amp;");
}
console.log(escapeHtml("a < b && c"));
