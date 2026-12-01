const feed = document.querySelector("#feed");
feed.addEventListener("click", (event) => {
  const post = event.target.closest(".post");
  if (post) console.log("Open post", post.dataset.id);
});
for (const id of [10, 11]) {
  const li = document.createElement("li");
  li.className = "post";
  li.dataset.id = id;
  li.textContent = "Post " + id;
  feed.append(li);
}
feed.lastElementChild.click();
