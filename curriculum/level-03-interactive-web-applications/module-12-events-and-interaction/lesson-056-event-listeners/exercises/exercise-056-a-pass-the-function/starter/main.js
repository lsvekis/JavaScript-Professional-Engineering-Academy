let likes = 0;
function addLike() {
  likes++;
  document.querySelector("#likes").textContent = likes;
}
document.querySelector("#like").addEventListener("click", addLike());
document.querySelector("#like").click();
document.querySelector("#like").click();
console.log(likes);
