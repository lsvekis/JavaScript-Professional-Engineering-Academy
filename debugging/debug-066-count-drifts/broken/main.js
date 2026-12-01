const state = {
  messages: [{ id: 1, read: false }, { id: 2, read: false }],
  unread: 2
};
function markRead(id) {
  state.messages.find((m) => m.id === id).read = true;
  state.unread--;
}
const unreadCount = () => state.unread;
markRead(1);
markRead(1);
document.querySelector("#unread").textContent = unreadCount();
console.log("Unread: " + unreadCount());
