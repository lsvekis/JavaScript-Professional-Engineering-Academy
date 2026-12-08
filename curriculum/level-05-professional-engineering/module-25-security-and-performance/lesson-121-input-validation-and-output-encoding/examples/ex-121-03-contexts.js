const value = `Tom & "Jerry" <b>'s</b>`;
const html = (s) => s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
console.log("HTML text: <p>" + html(value) + "</p>");
console.log('attribute: <input value="' + html(value) + '">');
console.log("URL:       /search?q=" + encodeURIComponent(value));
console.log("JSON:      " + JSON.stringify({ q: value }));
