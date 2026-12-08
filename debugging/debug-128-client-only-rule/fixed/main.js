const bookings = { ada: 2 };
const api = { book(user) { if ((bookings[user] || 0) >= 2) return "limit reached"; bookings[user] = (bookings[user] || 0) + 1; return "booked " + bookings[user]; } };
const page = { book(user) { if ((bookings[user] || 0) >= 2) return "limit reached"; return api.book(user); } };
console.log("page: " + page.book("ada"));
console.log("api: " + api.book("ada"));
