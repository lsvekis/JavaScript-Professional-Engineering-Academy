class BookingService extends EventTarget {
  book(member, cls) {
    this.dispatchEvent(new CustomEvent("booked", { detail: { member, cls } }));
  }
}
const service = new BookingService();
const onBooked = (e) => console.log("booked:", e.detail.member, e.detail.cls);
service.addEventListener("booked", onBooked);
service.book("Ada", "Yoga");
service.removeEventListener("booked", onBooked);
service.book("Sam", "Spin");
console.log("done");
