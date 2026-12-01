const comments = ["Nice!", "<img src=x onerror=alert(1)>"];
const list = document.querySelector("#comments");
list.replaceChildren(...comments.map((c) => {
  const li = document.createElement("li");
  li.textContent = c;
  return li;
}));
console.log(list.querySelectorAll("img").length, list.lastElementChild.textContent.length);
