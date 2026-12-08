const state = {
  messages: [{ id: 1, read: false }, { id: 2, read: false }]
};
function markRead(id) {
  state.messages.find((m) => m.id === id).read = true;
}
const unreadCount = () => state.messages.filter((m) => !m.read).length;
markRead(1);
markRead(1);
document.querySelector("#unread").textContent = unreadCount();
console.log("Unread: " + unreadCount());
