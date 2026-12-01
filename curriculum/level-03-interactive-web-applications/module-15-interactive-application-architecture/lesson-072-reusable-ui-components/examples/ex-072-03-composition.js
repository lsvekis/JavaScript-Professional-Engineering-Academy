const el = (tag, props = {}, ...children) => {
  const node = Object.assign(document.createElement(tag), props);
  node.append(...children);
  return node;
};
const Avatar = (name) => el("span", { className: "avatar", textContent: name[0] });
const UserRow = (user) => el("li", {}, Avatar(user.name), " " + user.name);
const UserList = (users) => el("ul", {}, ...users.map(UserRow));
document.querySelector("#app").append(UserList([{ name: "Ada" }, { name: "Lin" }]));
console.log(document.querySelector("#app ul").children.length, document.querySelector("#app").textContent);
