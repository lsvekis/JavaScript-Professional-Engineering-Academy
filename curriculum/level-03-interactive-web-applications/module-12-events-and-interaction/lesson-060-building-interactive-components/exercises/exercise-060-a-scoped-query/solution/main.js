function createLike(root) {
  let likes = 0;
  const span = root.querySelector("span");
  root.querySelector("button").addEventListener("click", () => {
    likes++;
    span.textContent = likes;
  });
}
document.querySelectorAll(".like").forEach(createLike);
document.querySelector("#post-2 button").click();
console.log(document.querySelector("#post-1 span").textContent, document.querySelector("#post-2 span").textContent);
