const text = JSON.stringify({ title: "Launch", at: new Date(Date.UTC(2027, 4, 1)) }, null, 2);
console.log(text);
const event = JSON.parse(text, (key, value) => (key === "at" ? new Date(value) : value));
console.log(event.at instanceof Date, event.at.getUTCMonth());
