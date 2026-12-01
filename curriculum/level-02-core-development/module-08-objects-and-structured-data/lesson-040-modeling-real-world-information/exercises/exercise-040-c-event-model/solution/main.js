const events = [];
const bookings = [];
let eventNo = 1, bookingNo = 1;
function addEvent(title, capacity) {
  const event = { id: "e" + eventNo++, title, capacity };
  events.push(event);
  return event.id;
}
function seatsLeft(eventId) {
  const event = events.find((e) => e.id === eventId);
  const taken = bookings.filter((b) => b.eventId === eventId).reduce((s, b) => s + b.seats, 0);
  return event.capacity - taken;
}
function book(eventId, name, seats) {
  if (seats > seatsLeft(eventId)) throw new Error("Not enough seats");
  const booking = { id: "k" + bookingNo++, eventId, name, seats };
  bookings.push(booking);
  return booking.id;
}
const id = addEvent("Workshop", 10);
book(id, "Ada", 4);
book(id, "Linus", 5);
console.log(seatsLeft(id));
try {
  book(id, "Grace", 2);
} catch (e) {
  console.log(e.message);
}
