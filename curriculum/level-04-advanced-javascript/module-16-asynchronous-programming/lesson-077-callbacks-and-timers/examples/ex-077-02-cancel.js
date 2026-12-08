const reminder = setTimeout(() => console.log("Reminder: meeting in 5 minutes"), 30);
const cancelled = setTimeout(() => console.log("This never prints"), 30);
clearTimeout(cancelled);
console.log("one reminder scheduled, one cancelled");
